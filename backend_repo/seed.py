from datetime import datetime, timedelta, timezone

from sqlalchemy import text

from app import create_app
from app.academic_structure.models import Module, Session, SessionEnrolment
from app.access_control.models import User
from app.attendance.models import AttendanceRecord
from app.extensions import db


def seed():
    db.session.execute(text("TRUNCATE users, modules RESTART IDENTITY CASCADE"))

    tutor = User(name="Dr Lee", sso_id="dr.lee")
    mia = User(name="Mia Chen", sso_id="mia.chen")
    sam = User(name="Sam Ali", sso_id="sam.ali")
    module = Module(name="Software Architecture and Design")
    db.session.add_all([tutor, mia, sam, module])
    db.session.flush()

    now = datetime.now(timezone.utc)
    session = Session(
        module_id=module.id,
        tutor_id=tutor.id,
        starts_at=now - timedelta(minutes=5),
        ends_at=now + timedelta(hours=8),
    )
    db.session.add(session)
    db.session.flush()

    students = [mia, sam]
    db.session.add_all(
        [SessionEnrolment(session_id=session.id, student_id=s.id) for s in students]
    )

    db.session.flush()


    db.session.add_all(
        [AttendanceRecord(session_id=session.id, student_id=s.id) for s in students]
    )

    db.session.commit()
    print("Seeded")


if __name__ == "__main__":
    with create_app().app_context():
        seed()
