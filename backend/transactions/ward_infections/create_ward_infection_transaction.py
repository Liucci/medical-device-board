from ward_infections.add_ward_infection import add_ward_infection
from schemas.ward_infection_schemas import AddWardInfectionRequest
from supabase import Client
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction

def create_ward_infection_transaction(
                                    client:Client,
                                    ward_infection: AddWardInfectionRequest,
                                    hospital_id: str
):

    print("create_ward_infection_transaction")

    created_ward_infection = add_ward_infection(
                                                client=client, 
                                                ward_infection=ward_infection,
                                                hospital_id=hospital_id
                                            )
    update_area_last_updated_transaction(
                                        client=client,
                                        hospital_id=hospital_id,
                                        stock=False,
                                        ward=True
                                        )
    return created_ward_infection