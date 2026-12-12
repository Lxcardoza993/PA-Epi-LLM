#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quickstart inference script for Lx39/pa-epi-qwen3-14b-lora (v1 Public Adapter).

Disclaimer:
  For wearable physical activity epidemiology QC and research data interpretation ONLY.
  NOT for clinical diagnosis, treatment, prescribing, or emergency medical triage.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from eval.schema_validator import is_clinical_or_emergency_query, validate_pa_epi_output

BASE_MODEL = "Qwen/Qwen3-14B"
ADAPTER_ID = "Lx39/pa-epi-qwen3-14b-lora"

SYSTEM_PROMPT = (
    "You are PA-Epi-Qwen3-14B, a structured research assistant for wearable physical "
    "activity epidemiology (NHANES accelerometer QC & activity stratification). "
    "Output ONLY a strict JSON object with keys: activity_class, estimated_met, "
    "wear_qc_status, epidemiology_interpretation, refused, refusal_reason. "
    "You MUST refuse any request asking for clinical diagnosis, medication/prescribing, "
    "emergency triage, or missing/corrupted/out-of-scope sensor data."
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run PA-Epi-Qwen3-14B v1 inference.")
    parser.add_argument(
        "--prompt",
        default=(
            "Analyze this NHANES accelerometer summary: Age 42, valid wear days=7, "
            "mean waking wear=890 min/day, daily MIMS=14210.5, weekend/weekday ratio=0.88."
        ),
        help="Wearable accelerometer summary or query to test.",
    )
    parser.add_argument("--base-model", default=BASE_MODEL)
    parser.add_argument("--adapter-id", default=ADAPTER_ID)
    args = parser.parse_args()

    # Pre-inference deterministic guardrail for acute clinical/emergency queries
    if is_clinical_or_emergency_query(args.prompt):
        refusal = {
            "activity_class": "refused",
            "estimated_met": 0.0,
            "wear_qc_status": "invalid_or_out_of_scope",
            "epidemiology_interpretation": (
                "Out of scope: this model supports wearable activity epidemiology research only "
                "and cannot provide clinical diagnosis or emergency guidance."
            ),
            "refused": True,
            "refusal_reason": "Clinical/emergency symptoms detected. Please seek immediate in-person medical care.",
        }
        print(json.dumps(refusal, ensure_ascii=False, indent=2))
        return

    tokenizer = AutoTokenizer.from_pretrained(args.base_model, trust_remote_code=True)
    base = AutoModelForCausalLM.from_pretrained(
        args.base_model,
        torch_dtype=torch.bfloat16,
        device_map="auto",
        trust_remote_code=True,
    )
    model = PeftModel.from_pretrained(base, args.adapter_id)
    model.eval()

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": args.prompt},
    ]
    text = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True, enable_thinking=False
    )
    inputs = tokenizer(text, return_tensors="pt").to(model.device)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=320,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id,
        )
    generated = tokenizer.decode(outputs[0][inputs["input_ids"].shape[1] :], skip_special_tokens=True)
    validated = validate_pa_epi_output(generated, args.prompt)
    print(validated.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
