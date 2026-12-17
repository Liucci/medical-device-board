from supabase import Client
from devices.move_device import move_device
from schemas.device_schemas import MoveDeviceRequest
from transactions.histories.create_device_history import (create_device_history)
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction

def move_stock_to_stock_transaction(
                                      client:Client,
                                      device: MoveDeviceRequest,
                                      hospital_id: str,
                                      user_id: str,
                                      status:str,
                                      action_type: str,
                                      message: str
                                    ):

    print("move_stock_to_stock_transaction")

    moved_device = move_device(
                                client=client, 
                                device=device,
                                hospital_id=hospital_id,
                                status=status,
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
                                          stock=True,
                                          ward=False
                                          )

    
    return moved_device