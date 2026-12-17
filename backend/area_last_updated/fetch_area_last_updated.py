from supabase import Client
def fetch_area_last_updated(
                            client:Client,
                            hospital_id:str
                           ):
    print("fetch_area_last_updated")
    response = (
                client
                .table("area_last_updated")
                .select("stock_updated_at, ward_updated_at")
                .eq("hospital_id",hospital_id)
                .limit(1)
                .execute()
               )
    return response.data[0] if response.data else None