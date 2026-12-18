from supabase import Client
from datetime import datetime, timezone
def add_area_last_updated(
                          client:Client,
                          hospital_id:str,
                          stock:bool,
                          ward:bool
                         ):
    print("add_area_last_updated")
    now = datetime.now(timezone.utc).isoformat()
    response = (
                client
                .table("area_last_updated")
                .insert({
                         "hospital_id": hospital_id,
                         "stock_updated_at": now if stock else None,
                         "ward_updated_at": now if ward else None,
                         "created_at": now,
                         "updated_at": now
                        })
                .execute()
               )
    return response.data[0]