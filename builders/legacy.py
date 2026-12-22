"""为两个 v0.4 场景提供统一的出题与复算接口。"""

from . import acc, budget

_MODULES = {"acc": acc, "budget": budget}


def make(fam, kind, variant, changed):
    module = _MODULES[fam]
    example = module.make(kind, variant, changed)
    spec = module.SPECS[kind]
    if kind == "M03" and changed:
        lines = example["prompt"].split("\n\n")
        lines.remove(module.MOVE)
        lines.append(module.MOVE)
        example["prompt"] = "\n\n".join(lines)
    example["prompt"] = "请从 inputs/ 取数，将答案写入 result.json。\n\n" + example["prompt"]
    example["basis"] = spec["skill_basis"]
    example["delta"] = spec["before"] + " → " + spec["after"]
    return example


def reference(fam, files, kind, variant, changed):
    return _MODULES[fam].reference(files, kind, variant, changed)
