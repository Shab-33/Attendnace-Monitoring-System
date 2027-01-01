from datetime import datetime
from enum import Enum

from sqlalchemy import DateTime, ForeignKeyConstraint, UniqueConstraint
from sqlalchemy import Enum as SqlEnum
from sqlalchemy.orm import Mapped, mapped_column

from app.extensions import db


class AttendanceStatus(Enum):
    PRESENT = "PRESENT"
    ABSENT = "ABSENT"
    AUTHORISED_ABSENCE = "AUTHORISED_ABSENCE"
    LATE_ARRIVAL = "LATE_ARRIVAL"
    LEFT_EARLY = "LEFT_EARLY"
    NOT_RECORDED = "NOT_RECORDED"


class AttendanceRecord(db.Model):
    __tablename__ = "attendance_records"
    __table_args__ = (
        # One key over both columns, so the pair must be a real enrolment
        ForeignKeyConstraint(
            ["session_id", "student_id"],
            ["session_enrolments.session_id", "session_enrolments.student_id"],
        ),
        # One record per student per session
        UniqueConstraint("student_id", "session_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int]
    student_id: Mapped[int]
    status: Mapped[AttendanceStatus] = mapped_column(
        SqlEnum(AttendanceStatus, name="attendance_status"),
        default=AttendanceStatus.NOT_RECORDED,
    )
    # Empty until the student registers or the tutor marks them
    recorded_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
