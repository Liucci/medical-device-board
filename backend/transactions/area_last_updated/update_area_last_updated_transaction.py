from supabase import Client
from area_last_updated.fetch_area_last_updated import fetch_area_last_updated
from area_last_updated.add_area_last_updated import add_area_last_updated
from area_last_updated.update_area_last_updated import update_area_last_updated
def update_area_last_updated_transaction(
                                         client:Client,
                                         hospital_id:str,
                                         stock:bool,
                                         ward:bool
                                        ):
    print("update_area_last_updated_transaction")
    existing = fetch_area_last_updated(client, hospital_id)
    if not existing:
        return add_area_last_updated(client, hospital_id, stock, ward)
    return update_area_last_updated(client, hospital_id, stock, ward)