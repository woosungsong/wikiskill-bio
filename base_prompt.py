"""base.py(Qwen)와 Gemini가 같이 쓰는 프롬프트. base.py의 prompt를 그대로 복사함."""
PROMPT = '\nClassify this bright-field microscopy image patch.\nSet result to 0 for dead or 1 for alive.\nUse only visible image evidence. Do not infer from treatment or other metadata.\nIn observation, give three short, directly visible features.\nIn description, give three short reasons supporting the classification.\nReturn only the requested JSON object.\n'
SCHEMA_DESC = "result: 0=dead, 1=alive; observation: 3 strings; description: 3 strings"
