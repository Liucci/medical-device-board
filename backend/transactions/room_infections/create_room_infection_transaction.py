from room_infections.add_room_infection import add_room_infection
from schemas.room_infection_schemas import AddRoomInfectionRequest
from supabase import Client
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction
def create_room_infection_transaction(
                                        client:Client,
                                        room_infection: AddRoomInfectionRequest,
                                        hospital_id: str
                                     ):

    print("create_room_infection_transaction")

    created_room_infection = add_room_infection(
                                                client=client, 
                                                room_infection=room_infection,
                                                hospital_id=hospital_id
    )
    update_area_last_updated_transaction(
                                          client=client,
                                          hospital_id=hospital_id,
                                          stock=False,
                                          ward=True
    )
    return created_room_infection