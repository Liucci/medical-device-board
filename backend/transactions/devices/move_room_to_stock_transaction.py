from supabase import Client
from devices.fetch_devices import fetch_devices_by_room_id
from devices.finish_standby import (finish_standby,clear_standby)
from devices.move_device import move_device, move_device_to_stock

from rooms.update_rooms import clear_room_patientname
from schemas.device_schemas import MoveDeviceRequest
from schemas.room_schemas import ClearRoomPatientRequest
from transactions.histories.create_device_history import (create_device_history)
from room_infections.delete_room_infections import delete_room_infections_by_room_id
from transactions.hospital_settings.fetch_hospital_settings_transaction import (fetch_hospital_settings_transaction)
from transactions.tasks.delete_device_tasks_transaction import delete_device_tasks_transaction
from transactions.tasks.create_device_tasks_transaction import create_device_tasks_transaction
from transactions.area_last_updated.update_area_last_updated_transaction import update_area_last_updated_transaction
def move_room_to_stock_transaction(
                                    client:Client,
                                    device: MoveDeviceRequest,
                                    room: ClearRoomPatientRequest,
                                    hospital_id: str,
                                    user_id: str,
                                    patient_name:str,
                                    status: str,
                                    action_type: str,
                                    message: str
                                  ):

    print("move_room_to_stock_transaction")
    # Hospital Settings取得
    hospital_settings = fetch_hospital_settings_transaction(
                                                        client=client,
                                                        hospital_id=hospital_id
    )

    # 機器移動
    if hospital_settings["clear_device_info_on_stock"]:
    #room to stock時機器情報クリア
        moved_device = move_device_to_stock(
                                            client=client,
                                            device=device,
                                            hospital_id=hospital_id,
                                            status=status,
                                            user_id=user_id
        )
    else:
    #room to stock時機器情報保持
        moved_device = move_device(
                                    client=client,
                                    device=device,
                                    hospital_id=hospital_id,
                                    status=status,
                                    user_id=user_id
        )
    # standby解除
    finish_standby(
                      client=client,
                      device=device,
                      hospital_id=hospital_id,
                      user_id=user_id
                  )



    # task削除
    delete_device_tasks_transaction(
                                            client=client,
                                            device_id=device.id,
                                            new_status="stock",
                                            hospital_id=hospital_id
                                        )

    create_device_tasks_transaction(
                                    client=client,
                                    device_id=device.id,
                                    new_status="stock",
                                    hospital_id=hospital_id
                                )
    #roomの機器台数が0台で移動元の患者名削除
    room_devices = fetch_devices_by_room_id(
                                            client=client, 
                                            room_id=room.id,
                                            hospital_id=hospital_id)
    room_devices_count = len(room_devices)
    print("病室機器数 =", room_devices_count)
    if room_devices_count == 0:
         clear_room_patientname(
                            client=client, 
                            room=room,
                            hospital_id=hospital_id,
                            patient_name=""
                          )
         #感染情報削除
         delete_room_infections_by_room_id(
                                          client=client, 
                                          room_id=room.id,
                                          hospital_id=hospital_id
                                       )


    


    # 履歴作成
    create_device_history(
                        client=client, 
                        device_id=device.id,
                        hospital_id=hospital_id,
                        action_by=user_id,
                        action_type=action_type,
                        message=message
                     )
    clear_standby(
                      client=client,
                      device=device,
                      hospital_id=hospital_id,
                      user_id=user_id
                  )

    update_area_last_updated_transaction(
                                          client=client,
                                          hospital_id=hospital_id,
                                          stock=True,
                                          ward=True
                                          )


    return moved_device