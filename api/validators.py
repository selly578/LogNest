from pydantic import BaseModel, ConfigDict
from typing import Optional, Any, Literal


class LogPayload(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    level: Literal["ERR", "WARN", "INFO", "SUCCESS", "DEBUG"]
    message: Optional[str] = None
    metadata: Optional[dict[str, Any]] = None
    exception: Optional[str] = None


class Validator:
    def __init__(self, payload: str):
        self.payload = payload

    def validate(self) -> str | list[object]:
        try:
            data = LogPayload.model_validate_json(self.payload)

            return data, False

        except Exception as e:
            errors = []
            for error in e.errors():
                field = ".".join(str(x) for x in error["loc"]) or "JSON"
                print(f"Field   : {field}")
                print(f"Error   : {error['msg']}")
                print(f"Type    : {error['type']}")
                print("-" * 40)
                errors.append(
                    {"field": field, "error": error["msg"], "type": error["type"]}
                )
            return errors, True
