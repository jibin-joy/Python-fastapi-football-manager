from models import Player

def create_player(db, player):
    db_player = Player(**player.dict())
    db.add(db_player)
    db.commit()
    db.refresh(db_player)
    return db_player


def get_players(db):
    return db.query(Player).all()


def get_player(db, player_id):
    return db.query(Player).filter(Player.id == player_id).first()


def update_player(db, player_id, player_data):
    player = get_player(db, player_id)
    if not player:
        return None

    for key, value in player_data.dict().items():
        setattr(player, key, value)

    db.commit()
    return player


def delete_player(db, player_id):
    player = get_player(db, player_id)
    if not player:
        return False

    db.delete(player)
    db.commit()
    return True