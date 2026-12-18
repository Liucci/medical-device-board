from supabase import Client
from devices.add_device import add_device
from stock_areas.fetch_stock_areas import fetch_stock_area
from device_types.fetch_device_type import fetch_device_type
from device_models.fetch_device_models import fetch_device_model
from schemas.device_schemas import AddDeviceRequest
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction

def create_device_transaction(
                                client:Client,
                                device: AddDeviceRequest,
                                hospital_id: str,
                                user_id: str,
                                #stock_area_id: int,
                                status: str,
                                action_type: str,
                                message: str
                             ):

    print("create_device_transaction")

    stock_area = fetch_stock_area(
                                    client,
                                    device.stock_area_id,
                                    hospital_id
                                 )

    device_type = fetch_device_type(
                                    client,
                                    device.type,
                                    hospital_id
                                   )

    device_model = fetch_device_model(
                                       client, 
                                       device.model,
                                       hospital_id
                                     )
   #frontのquantityで指定した台数分for inで回して複数台登録する
   #created_devices=[] listに格納しlistを返す 
    created_devices = []
    for _ in range(device.quantity):
      created_device = add_device(
                                  client=client,
                                  device=device,
                                  hospital_id=hospital_id,
                                  #stock_area_id=stock_area_id,
                                  status=status
                                 )

      (
         client
            .table("device_histories")
            .insert({
                      "hospital_id": hospital_id,
                      "device_id": created_device["id"],
                      "action_by": user_id,
                      "action_type": action_type,
                      "message": message,
                      "device_type_name": device_type["name"],
                      "device_model_name": device_model["name"],
                      "stock_area_name": stock_area["name"]
                    })
            .execute()
        )

      created_devices.append(created_device)
      update_area_last_updated_transaction(
                                            client=client,
                                            hospital_id=hospital_id,
                                            stock=(status == "stock"),
                                            ward=(status == "room")
      )
    return created_device