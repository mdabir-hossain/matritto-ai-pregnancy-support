from dataclasses import dataclass

from fastapi import HTTPException, Query


@dataclass(frozen=True)
class CurrentUserContext:
    prototype_user_id: str
    verified_subject_id: str | None = None
    auth_mode: str = "prototype_user_id"
    request_source: str = "api"

    @property
    def user_id(self) -> str:
        return self.verified_subject_id or self.prototype_user_id


def get_current_user_context(user_id: str = Query(..., min_length=1)) -> CurrentUserContext:
    # TODO(auth): Replace this prototype query-parameter boundary with a verified auth provider subject.
    return CurrentUserContext(prototype_user_id=user_id)


def require_owned_resource(context_user_id: str, resource_user_id: str) -> None:
    if context_user_id != resource_user_id:
        raise HTTPException(status_code=404, detail="Timeline item not found")
