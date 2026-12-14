from database import SessionLocal, Log

db = SessionLocal()

mock_data = [
    Log(id_person=1, type="human_without_all"),
    Log(id_person=1, type="human_with_helmet"),
    Log(id_person=1, type="human_with_vest"),
    Log(id_person=1, type="human_ok"),
]

db.add_all(mock_data)
db.commit()
db.close()
print("Моки успешно добавлены!")
