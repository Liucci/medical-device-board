from ward_infections.delete_ward_infections import delete_ward_infections
from schemas.ward_infection_schemas import DeleteWardInfectionsRequest
from supabase import Client
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction

def delete_ward_infections_transaction(
                                        client:Client,
                                        ward_infection: DeleteWardInfectionsRequest,
                                        hospital_id: str
                                    ):

    print("delete_ward_infections_transaction")

    delete_ward_infections(
                            client, 
                            ward_infection,
                            hospital_id
                        )
    
    update_area_last_updated_transaction(
                                    client=client,
                                    hospital_id=hospital_id,
                                    stock=False,
                                    ward=True
                                   )