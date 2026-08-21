from enum import StrEnum
from typing import Optional, Any
from pydantic import BaseModel, Field

class ChangeType(StrEnum):
    ADDED = "added"
    REMOVED = "removed"
    TYPE_CHANGED = "type_changed"

class Change(BaseModel):
    path: str 
    change_type: ChangeType
    old_type: Optional[str] = None
    new_type: Optional[str] = None
    old_value: Optional[Any] = None
    new_value: Optional[Any] = None

class DiffReport(BaseModel):
    changes: list[Change] = Field(default_factory=list)

    @property
    def added(self) -> list[Change]:
        return [c for c in self.changes if c.change_type == ChangeType.ADDED]

    @property
    def removed(self) -> list[Change]:
        return [c for c in self.changes if c.change_type == ChangeType.REMOVED]

    @property
    def type_changed(self) -> list[Change]:
        return [c for c in self.changes if c.change_type == ChangeType.TYPE_CHANGED]

    @property
    def has_changes(self):
        return (len(self.changes) > 0)
    
    def __len__(self):
        return len(self.changes)

    