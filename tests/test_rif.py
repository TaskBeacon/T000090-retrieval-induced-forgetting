from collections import Counter
from pathlib import Path
from types import SimpleNamespace
import yaml
from src.utils import generate_rif_session_plan, normalize_response, summarize_final_test


def test_plan():
    settings = SimpleNamespace(**yaml.safe_load(Path("config/config.yaml").read_text(encoding="utf8"))["task"])
    plan = generate_rif_session_plan(settings,999)
    assert list(map(len,plan.values())) == [48,36,120,48]
    rows = [p.to_dict() for p in plan["final_test"]]
    assert rows[0]["exemplar"] == "锯子"
    assert all(p["exemplar"] not in p["cue"] for p in rows)
    assert all(p["item_status"] == "rp_plus" for p in rows[-12:])
    assert set(Counter(p.to_dict()["exemplar"] for p in plan["retrieval_practice"]).values()) == {3}
    assert plan["distractor"][0].to_dict()["problem"] == "51 + 20 = ?"


def test_rif_score():
    assert normalize_response(" 蓝 色 ") == "蓝色"
    rows = [dict(stage="final_test",item_status=s,response_correct=s!="rp_minus")
            for s in ("rp_minus","nrp","rp_plus")]
    result = summarize_final_test(rows)
    assert result["rif_score"] == 1 and result["facilitation_score"] == 0
    assert result["rp_minus_mean_correct_rt"] is None
