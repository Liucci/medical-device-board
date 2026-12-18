from supabase import Client
from devices.finish_standby import finish_standby
from schemas.device_schemas import FinishStandbyRequest
from transactions.histories.create_device_history import (create_device_history)
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction
def finish_standby_transaction(
                                client:Client,
                                 device: FinishStandbyRequest,
                                 hospital_id: str,
                                 user_id: str,
                                 action_type: str,
                                 message: str
                               ):

    print("finish_standby_transaction")

    updated_device = finish_standby(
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