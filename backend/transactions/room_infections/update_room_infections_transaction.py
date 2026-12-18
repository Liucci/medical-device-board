from room_infections.add_room_infection import add_room_infection
from room_infections.delete_room_infections import delete_room_infections_by_room_id
from room_infections.fetch_room_infections import fetch_room_infections_by_room_id
from schemas.room_infection_schemas import AddRoomInfectionRequest,UpdateRoomInfectionsRequest
from supabase import Client
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction
def update_room_infections_transaction(
                                       client:Client,
                                       room_infection: UpdateRoomInfectionsRequest, 
                                       hospital_id: str
                                       ):

    print("update_room_infections_transaction")
    #まずroomIdに紐づく感染症を削除
    delete_room_infections_by_room_id(
                                      client, 
                                      room_infection.room_id, 
                                      hospital_id
                                      )

    for infection_type_id in room_infection.infection_type_ids:
        add_room_infection( 
                            client, 
                            AddRoomInfectionRequest(
                                                    room_id=room_infection.room_id, 
                                                    infection_type_id=infection_type_id
                            ),
                            hospital_id
                            )
    update_area_last_updated_transaction(
                                        client=client,
                                        hospital_id=hospital_id,
                                        stock=False,
                                        ward=True
        )
    return fetch_room_infections_by_room_id(
                                            client, 
                                            room_infection.room_id,
                                            hospital_id
                                            )