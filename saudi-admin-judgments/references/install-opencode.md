# Install in OpenCode

## Global
Unzip so the folder is:
`~/.config/opencode/skills/saudi-admin-judgments/SKILL.md`

## Project only
Unzip so the folder is:
`<project>/.opencode/skills/saudi-admin-judgments/SKILL.md`

OpenCode also discovers compatible `.agents/skills/` and `.claude/skills/` locations. Restart/reload OpenCode if the skill is not listed.

Optional permission in `opencode.jsonc`:
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "permission": {
    "skill": {"saudi-admin-judgments": "allow"}
  }
}
```

Suggested prompt:
`استخدم مهارة saudi-admin-judgments لتحليل هذه الأحكام، استخرج النص حرفيا، أنشئ بطاقات أحكام ومصفوفة سوابق، وعلّم أي رقم منخفض الثقة من OCR.`
