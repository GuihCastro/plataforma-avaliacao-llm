"""Reanalisa arquivos preservados. Não chama modelos e não escreve resultados."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from datetime import datetime
from pathlib import Path


def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def truth(value):
    return str(value).strip().lower() == "true"


def analyze(root):
    dataset = root / "eval/datasets/test_cases.csv"
    cases = rows(dataset)
    comparison_dir = root / "eval/results/execucoes/20261126-200844"
    comparison = rows(comparison_dir / "comparacao.csv")
    meta = json.loads((comparison_dir / "comparacao.csv.metadata.json").read_text(encoding="utf-8"))
    regression = rows(root / "eval/results/execucoes/20261123-213619/regressao.csv")
    human = rows(root / "eval/results/human_review_30_calibrated.csv")
    counts = Counter(row["expected"] for row in cases)
    original_bytes = dataset.read_bytes()
    digest = hashlib.sha256(original_bytes).hexdigest()
    lf_bytes = original_bytes.replace(b"\r\n", b"\n")
    crlf_digest = hashlib.sha256(lf_bytes.replace(b"\n", b"\r\n")).hexdigest()
    recorded_digest = meta["dataset"]["sha256"]
    result = {"dataset": {"sha256_raw": digest, "sha256_recorded": recorded_digest, "matches_metadata_raw": digest == recorded_digest, "sha256_crlf_variant": crlf_digest, "matches_metadata_crlf_variant": crlf_digest == recorded_digest, "cases": len(cases), "distinct_inputs": len({r['input'] for r in cases}), "categories": dict(counts)}, "baseline": {"strategy": "constant Hardware, retrospective", "correct": counts["Hardware"], "n": len(cases), "accuracy": counts["Hardware"] / len(cases)}, "models": {}}
    expected_inputs = {r["input"] for r in cases}
    labels = {label.lower() for label in counts}
    for model in ("qwen2.5:1.5b", "llama3.2:3b", "gemma3:1b"):
        group = [r for r in comparison if r["model"] == model]
        normalized = [r["response"].strip().lower().strip(".,!?;:") for r in group]
        record = {"n": len(group), "distinct_inputs": len({r['input'] for r in group}), "same_inputs_as_dataset": {r['input'] for r in group} == expected_inputs, "exact_correct": sum(truth(r["correct"]) for r in group), "empty_responses": sum(not r["response"].strip() for r in group), "model_errors": sum(bool(r["model_error"].strip()) for r in group), "outside_labels": sum(r not in labels for r in normalized), "by_category": {}}
        for category in counts:
            subset = [r for r in group if r["expected"] == category]
            record["by_category"][category] = {"correct": sum(truth(r["correct"]) for r in subset), "n": len(subset)}
        for name in ("latency_seconds", "prompt_tokens", "completion_tokens", "total_tokens", "judge_calls", "judge_prompt_tokens", "judge_completion_tokens", "judge_total_tokens", "judge_ollama_duration_seconds"):
            measured = [r for r in group if int(r["judge_calls"]) > 0] if name.startswith("judge_") and name != "judge_calls" else group
            values = [r[name].strip() for r in measured]
            record[name + "_sum"] = None if any(v == "" for v in values) else round(sum(float(v) for v in values), 4)
        result["models"][model] = record
    judge_calls = [r for r in comparison if int(r["judge_calls"]) > 0]
    result["judge"] = {"python_positive": sum(truth(r["judge_correct"]) and int(r["judge_calls"]) == 0 for r in comparison), "requests": sum(int(r["judge_calls"]) for r in comparison), "valid_negative": sum(r["judge_correct"].strip().lower() == "false" and not r["judge_error"].strip() for r in judge_calls), "invalid_judgments": sum(not r["judge_correct"].strip() for r in judge_calls)}
    start = datetime.fromisoformat(meta["started_at_utc"].replace("Z", "+00:00"))
    finish = datetime.fromisoformat(meta["finished_at_utc"].replace("Z", "+00:00"))
    result["wall_seconds"] = (finish - start).total_seconds()
    original = sum(truth(r["original_correct"]) for r in regression)
    degraded = sum(truth(r["degraded_correct"]) for r in regression)
    result["regression"] = {"n": len(regression), "distinct_inputs": len({r['input'] for r in regression}), "original_correct": original, "degraded_correct": degraded, "delta_percentage_points": (degraded - original) * 100 / len(regression), "empty_original": sum(not r["original_response"].strip() for r in regression), "empty_degraded": sum(not r["degraded_response"].strip() for r in regression)}
    pairs = Counter((truth(r["human_correct"]), truth(r["judge_correct"])) for r in human)
    n = len(human)
    agreement = sum(v for (a, b), v in pairs.items() if a == b) / n
    chance = sum((sum(v for (a, b), v in pairs.items() if a == label) / n) * (sum(v for (a, b), v in pairs.items() if b == label) / n) for label in (False, True))
    result["historical_human_review"] = {"assessments": n, "distinct_inputs": len({r['input'] for r in human}), "agreement": agreement, "kappa": (agreement - chance) / (1 - chance) if chance != 1 else None}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    print(json.dumps(analyze(args.repo.resolve()), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
