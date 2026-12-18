from supabase import Client
from datetime import datetime, timezone
def update_area_last_updated(
                             client:Client,
                             hospital_id:str,
                             stock:bool,
                             ward:bool
                            ):
    print("update_area_last_updated")
    now = datetime.now(timezone.utc).isoformat()
    data = {"updated_at": now}
    if stock:
        data["stock_updated_at"] = now
    if ward:
        data["ward_updated_at"] = now
    response = (
                client
                .table("area_last_updated")
                .update(data)
                .eq("hospital_id",hospital_id)
                .execute()
               )
    return response.data[0]