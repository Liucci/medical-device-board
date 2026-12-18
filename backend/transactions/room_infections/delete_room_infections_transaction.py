from room_infections.delete_room_infections import delete_room_infections
from schemas.room_infection_schemas import DeleteRoomInfectionsRequest
from supabase import Client
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction
def delete_room_infections_transaction(
                                        client:Client,
                                        room_infection: DeleteRoomInfectionsRequest,
                                        hospital_id: str
                                      ):

    print("delete_room_infections_transaction")

    delete_room_infections(
                            client, 
                            room_infection,
                            hospital_id
                          )
    update_area_last_updated_transaction(
        client=client,
        hospital_id=hospital_id,
        stock=False,
        ward=True
        )