from supabase import Client
from devices.update_device_rental_dates import update_device_rental_dates
from schemas.device_schemas import UpdateDeviceRentalDatesRequest
from transactions.histories.create_device_history import (create_device_history)
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction
def update_device_rental_dates_transaction( 
                                            client:Client,
                                            device: UpdateDeviceRentalDatesRequest,
                                            hospital_id: str,
                                            user_id:str,
                                            action_type: str,
                                            message: str
                                           ):

    print("update_device_rental_dates_transaction")

    updated_device = update_device_rental_dates(
                                                client=client,
                                                device=device,
                                                hospital_id=hospital_id,
                                                user_id=user_id
                                                )
    create_device_history(
                            client=client, 
                            device_id=device.id,
                            hospital_id=hospital_id,
                            action_by=user_id,
                            action_type=action_type,
                            message=message
                        )
    
    update_area_last_updated_transaction(
               client=client,
               hospital_id=hospital_id,
               stock=(updated_device["status"] == "stock"),
               ward=(updated_device["status"] == "room")
   )

    return updated_device