def create_reservation(db: Session, reservation: ReservationCreate):
    # validação de conflito
    existing = db.query(Reservation).filter(
        Reservation.room_id == reservation.room_id,
        Reservation.end_time > reservation.start_time,
        Reservation.start_time < reservation.end_time
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Conflito de horário.")

    db_res = Reservation(**reservation.dict())
    db.add(db_res)
    db.commit()
    db.refresh(db_res)
    return db_res
