from fastapi import FastAPI, HTTPException, Header, Depends, Response,Request,Cookie
from fastapi.middleware.cors import (CORSMiddleware)
from pydantic import BaseModel
import os
#routes
from routes.inspection_routes import inspection_router
from routes.websocket_routes import router as websocket_router

from auth.login import (login_user)
from auth.logout import logout
from auth.fetch_current_user import (fetch_current_user)
from auth.refresh_token import (refresh_token)
from transactions.checks.check_user_active_transaction import check_user_active_transaction
from checks.check_permission import check_permission

from schemas.auth_schemas import RefreshTokenRequest
from schemas.invite_schemas import (CreateInviteCodeRequest)
from schemas.invite_schemas import (RegisterUserRequest)

#from schemas.hospital_schemas import CreateHospitalRequest
from schemas.invite_schemas import InviteFirstAdminRequest

from transactions.invites.invite_first_admin_transaction import invite_first_admin_transaction
from transactions.invites.register_first_admin_transaction import register_first_admin_transaction
                                                                                                                                   

from transactions.invites.register_user_transaction import (register_user_transaction)
from transactions.auth.fetch_current_user_transaction import fetch_current_user_transaction

from transactions.tasks.complete_maintenance_task_transaction import complete_maintenance_task_transaction
from transactions.tasks.update_maintenance_task_due_at_transaction import update_maintenance_task_due_at_transaction
from transactions.tasks.cancel_maintenance_task_transaction import cancel_maintenance_task_transaction
from transactions.tasks.create_both_maintenance_task_transaction import create_both_maintenance_task_transaction

from transactions.invites.create_invite_code_transaction import (create_invite_code_transaction)
from transactions.invites.get_invite_info_transaction import (get_invite_info_transaction)

from devices.fetch_devices import (fetch_devices)
from devices.add_device import (add_device)
from devices.fetch_stock_last_updated import fetch_stock_last_updated
from devices.fetch_ward_last_updated import fetch_ward_last_updated
from stock_areas.fetch_stock_areas import (fetch_stock_areas)
from wards.fetch_wards import (fetch_wards)
from rooms.fetch_rooms import (fetch_rooms)
from users.fetch_users import (fetch_users)
from hospitals.fetch_hospital import fetch_hospital

from device_types.fetch_device_type import (fetch_device_types )
from device_models.fetch_device_models import (fetch_device_models)
from maintenance_types.fetch_maintenance_types import fetch_maintenance_types

from tasks.fetch_maintenance_tasks_by_device_id import (fetch_maintenance_tasks_by_device_id)
from tasks.fetch_maintenance_tasks import (fetch_maintenance_tasks)
from histories.fetch_histories import (fetch_device_histories)
from maintenance_types.fetch_maintenance_types import (fetch_maintenance_types)

from schemas.device_schemas import (
                                        AddDeviceRequest,
                                        DeleteDeviceRequest,
                                        UpdateManagementNumberRequest,
                                        UpdateSerialNumberRequest,
                                        UpdateNoteRequest,
                                        UpdateMaintenanceDatesRequest,
                                        StartMaintenanceRequest,
                                        FinishMaintenanceRequest,
                                        StartStandbyRequest,
                                        FinishStandbyRequest,
                                        MoveDeviceRequest,
                                        UpdateDeviceRentalDatesRequest
                                    )
from schemas.stock_area_schemas import (AddStockAreaRequest,DeleteStockAreasRequest,UpdateStockAreaRequest,UpdateStockAreaOrdersRequest)
from schemas.ward_schemas import (AddWardRequest,WardResponse,DeleteWardRequest,UpdateWardRequest,UpdateWardOrdersRequest,)
from schemas.room_schemas import (AddRoomRequest,UpdateRoomRequest,UpdateRoomPatientRequest,DeleteRoomsRequest,ClearRoomPatientRequest)
from schemas.device_type_schemas import (AddDeviceTypeRequest,DeleteDeviceTypeRequest, UpdateDeviceTypeRequest,UpdateDeviceTypeOrdersRequest)
from schemas.device_model_schemas import (AddDeviceModelRequest,DeviceModelsResponse,DeleteDeviceModelsRequest, UpdateDeviceModelRequest)
from schemas.maintenance_type_schemas import (AddMaintenanceTypeRequest, UpdateMaintenanceTypeRequest, DeleteMaintenanceTypesRequest)
from schemas.maintenance_task_schemas import CompleteMaintenanceTaskRequest
from schemas.maintenance_task_schemas import (UpdateMaintenanceTaskDueAtRequest,CancelMaintenanceTaskRequest)
from schemas.maintenance_task_schemas import CreateBothMaintenanceTaskRequest
from schemas.ward_infection_schemas import (
                                            WardInfectionResponse,
                                            AddWardInfectionRequest,
                                            DeleteWardInfectionsRequest,
                                            UpdateWardInfectionsRequest,
                                        )

from inits.fetch_init_dashboard import (fetch_init_dashboard)

from transactions.devices.create_device_transaction import (create_device_transaction)
from transactions.devices.delete_device_transaction import ( delete_device_transaction ) 
from transactions.devices.update_management_number_transaction import (update_management_number_transaction)
from transactions.devices.update_serial_number_transaction import (update_serial_number_transaction)
from transactions.devices.update_note_transaction import (update_note_transaction)
from transactions.devices.update_device_rental_dates_transaction import (update_device_rental_dates_transaction)
from transactions.devices.update_maintenance_dates_transaction import (update_maintenance_dates_transaction)

from transactions.devices.start_maintenance_transaction import (start_maintenance_transaction)
from transactions.devices.finish_maintenance_transaction import (finish_maintenance_transaction)
from transactions.devices.start_standby_transaction import (start_standby_transaction)
from transactions.devices.finish_standby_transaction import (finish_standby_transaction)
from transactions.devices.move_stock_to_room_transaction import (move_stock_to_room_transaction)
from transactions.devices.move_stock_to_stock_transaction import move_stock_to_stock_transaction
from transactions.devices.move_room_to_stock_transaction import move_room_to_stock_transaction
from transactions.devices.move_room_to_room_transaction import move_room_to_room_transaction
from transactions.devices.move_room_to_room_new_patient_transaction import move_room_to_room_new_patient_transaction

from transactions.stock_areas.create_stock_area_transaction import create_stock_area_transaction
from transactions.stock_areas.delete_stock_area_transaction import delete_stock_area_transaction
from transactions.stock_areas.update_stock_area_transaction import (update_stock_area_transaction)
from transactions.stock_areas.update_stock_area_display_order_transaction import (update_stock_area_display_order_transaction)

from transactions.wards.create_ward_transaction import (create_ward_transaction)
from transactions.wards.delete_ward_transaction import (delete_ward_transaction)
from transactions.wards.update_ward_transaction import (update_ward_transaction)
from transactions.wards.update_ward_display_order_transaction import (update_ward_display_order_transaction)

from transactions.rooms.create_room_transaction import (create_room_transaction)
from transactions.rooms.update_room_transaction import (update_room_transaction,update_room_patientname_transaction)
from transactions.rooms.delete_rooms_transaction import delete_room_transaction

from transactions.device_types.create_device_type_transaction import (create_device_type_transaction)
from transactions.device_types.delete_device_type_transaction import (delete_device_type_transaction)
from transactions.device_types.update_device_type_transaction import update_device_type_transaction
from transactions.device_types.update_device_type_display_order_transaction import (update_device_type_display_order_transaction)

from transactions.device_models.create_device_model_transaction import (create_device_model_transaction)
from transactions.device_models.update_device_model_transaction import update_device_model_transaction
from transactions.device_models.delete_device_models_transaction import delete_device_models_transaction
from transactions.device_models.update_device_model_transaction import update_device_model_transaction

from transactions.maintenance_types.create_maintenance_type_transaction import create_maintenance_type_transaction
from transactions.maintenance_types.update_maintenance_type_transaction import update_maintenance_type_transaction
from transactions.maintenance_types.delete_maintenance_type_transaction import delete_maintenance_type_transaction

from schemas.ward_schemas import UpdateWardInfoRequest
from transactions.wards.update_ward_info_transaction import (update_ward_info_transaction,)
#exports
from schemas.export_schemas import  ExportHistoryPdfRequest
from transactions.exports.export_history_pdf_transaction import export_history_pdf_transaction
from fastapi.responses import StreamingResponse
from schemas.export_schemas import ExportHistoryPdfRequest
from transactions.exports.export_history_pdf_transaction import (export_history_pdf_transaction)
from schemas.export_schemas import (DeviceListExportSchemaRequest)
from transactions.exports.export_device_list_pdf_transaction import (export_device_list_pdf_transaction)
from transactions.exports.export_device_list_csv_transaction import (export_device_list_csv_transaction)
from transactions.exports.export_history_csv_transaction import (export_history_csv_transaction)
from schemas.export_schemas import ExportInspectionPdfRequest
from transactions.exports.create_inspection_pdf_transaction import create_inspection_pdf_transaction

from schemas.infection_type_schemas import (
                                            InfectionTypeResponse,
                                            AddInfectionTypeRequest,
                                            UpdateInfectionTypeRequest,
                                            DeleteInfectionTypesRequest,)
 
from schemas.room_infection_schemas import (
                                            RoomInfectionResponse,
                                                AddRoomInfectionRequest,
                                                DeleteRoomInfectionsRequest
                                            )

from infection_types.fetch_infection_types import fetch_infection_types
from room_infections.fetch_room_infections import fetch_room_infections
from ward_infections.fetch_ward_infections import fetch_ward_infections

from transactions.infection_types.create_infection_type_transaction import create_infection_type_transaction
from transactions.infection_types.update_infection_type_transaction import update_infection_type_transaction
from transactions.infection_types.delete_infection_types_transaction import delete_infection_types_transaction

from transactions.room_infections.create_room_infection_transaction import create_room_infection_transaction
from transactions.room_infections.delete_room_infections_transaction import delete_room_infections_transaction

from schemas.room_infection_schemas import UpdateRoomInfectionsRequest
from transactions.room_infections.update_room_infections_transaction import update_room_infections_transaction
from transactions.ward_infections.create_ward_infection_transaction import (create_ward_infection_transaction)
from transactions.ward_infections.delete_ward_infections_transaction import (delete_ward_infections_transaction)
from transactions.ward_infections.update_ward_infections_transaction import (update_ward_infections_transaction)

#運営用
from transactions.hospitals.fetch_hospital_management_transaction import (fetch_hospital_management_transaction)
from transactions.user_management.fetch_user_management_transaction import (fetch_user_management_transaction)

from schemas.hospital_schemas import (AddHospitalRequest,UpdateHospitalRequest)
from hospitals.add_hospital import add_hospital
from hospitals.update_hospital import update_hospital
from schemas.user_schemas import UpdateUserRequest
from users.update_user import update_user
from transactions.user_management.update_user_transaction import update_user_transaction

#useraccount編集用
from schemas.account_edit_schemas import (
                                                CreateAccountEditCodeRequest,
                                                UpdateMyAccountRequest,
                                                VerifyAccountEditCodeRequest
                                              )

from transactions.account_edits.create_account_edit_transaction import (create_account_edit_code_transaction)
from transactions.account_edits.verify_account_edit_transaction import (verify_account_edit_code_transaction)
from transactions.account_edits.update_my_account_transaction import (update_my_account_transaction)


#announce用
from schemas.announcement_schemas import (
                                            AddAnnouncementRequest,
                                            UpdateAnnouncementRequest
                                        )
from transactions.announcements.create_announcement_transaction import (create_announcement_transaction)
from transactions.announcements.update_announcement_transaction import (update_announcement_transaction)
from transactions.announcements.fetch_announcements_transaction import (fetch_announcements_transaction)
from transactions.announcements.fetch_active_announcements_transaction import fetch_active_announcements_transaction
from announcement_hospitals.fetch_announcement_hospitals import fetch_announcement_hospitals

#hospital setting用
from schemas.hospital_settings_schemas import (UpdateHospitalSettingsRequest)
from transactions.hospital_settings.fetch_hospital_settings_transaction import (fetch_hospital_settings_transaction)
from transactions.hospital_settings.update_hospital_settings_transaction import (update_hospital_settings_transaction)

from common.supabase_admin_provider import get_admin_client
from common.supabase_auth_provider import get_auth_client

#session
from session.create_session import create_session
from session.delete_session import delete_session
from session.update_session import update_session
from session.fetch_session import fetch_session
from auth.get_current_session import get_current_session
from schemas.session_schemas import BackendSession, PendingMfaSession
#passward reset
from schemas.password_reset_schemas import (CreatePasswordResetRequest)

from transactions.password_reset.create_password_reset_request_transaction import (create_password_reset_request_transaction)
from transactions.password_reset.send_password_reset_mail_transaction import send_password_reset_mail_transaction
from transactions.password_reset.update_password_reset_transaction import update_password_reset_transaction
from transactions.password_reset.init_password_reset_page_transaction import init_password_reset_page_transaction
from schemas.password_reset_schemas import UpdatePasswordResetRequest

#websocket
from websocket.connection_manager import connection_manager

#MFA
from schemas.auth_schemas import LoginRequest, MfaVerifyRequest, RefreshTokenRequest
from transactions.mfa.create_otp_transaction import create_otp_transaction
from transactions.mfa.resend_otp_transaction import resend_otp_transaction
from transactions.mfa.verify_otp_transaction import verify_otp_transaction
from users.fetch_user_for_mfa import fetch_user_for_mfa
from checks.check_user_is_active import check_user_is_active
from session.set_session_cookie import set_session_cookie
from transactions.mfa.verify_supa_auth_transaction import verify_supa_auth_transaction
from mfa.update_otp_try_count import update_otp_try_count
from mfa.update_otp_lock import update_otp_lock

#user login history
from common.get_ip_and_user_agent import get_ip_and_user_agent
from user_login_histories.add_user_login_history import add_user_login_history
from user_login_histories.fetch_user_login_histories import fetch_user_login_histories
from user_login_histories.fetch_user_login_histories import fetch_user_login_histories

from dotenv import load_dotenv
load_dotenv()
#本番環境、開発環境判定用APP_ENVを取得し判定する
APP_ENV = os.getenv("APP_ENV", "development")
IS_PRODUCTION = APP_ENV == "production"

app = FastAPI()
#originを指定してCORSを許可する
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        #local開発URL
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        #本番URL
        "https://devix.jp",
        "https://www.devix.jp",
        #以下開発用公開URL
        "https://develop.devix.jp",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(inspection_router)
app.include_router(websocket_router)
                                
@app.post("/login")
def login(
    body: LoginRequest,
    request: Request,
    response: Response,
):
    print("login")

    # 既存Sessionを削除
    old_session_id = request.cookies.get("session_id")
    if old_session_id:
        delete_session(old_session_id)

    response.delete_cookie(
        key="session_id",
        path="/",
    )

    # login前なのでservice keyでDBアクセスするためadmin権限
    client = get_admin_client()

    # ログイン可能なユーザーを取得
    user = fetch_user_for_mfa(
        client,
        body.email,
    )

    # ユーザーが存在しない場合も同じレスポンスを返す
    if not user:
        return {
            "success": True,
        }

    # ユーザー・ロック・病院の有効性を判定
    hospital = fetch_hospital(client, user.hospital_id)
    check_user_active_transaction(user, hospital)

    # MFA認証待ちSessionを作成
    pending_session = PendingMfaSession(
        user_id=user.id,
        email=user.email,
        password=body.password,
    )
    session_id = create_session(pending_session)

    # OTP発行・メール送信
    try:
        create_otp_transaction(client, user)
    except HTTPException:
        delete_session(session_id)
        raise
    except Exception:
        delete_session(session_id)
        raise HTTPException(
            status_code=503,
            detail="Unable to send verification code",
        )

    # Session IDをHttpOnly Cookieへ保存
    set_session_cookie(response, session_id)

    return {
        "success": True,
    }

# OTP再送信
@app.post("/mfa/resend")
def resend_mfa_route(
    response: Response,
    session_id: str | None = Cookie(default=None),
):
    print("resend_mfa_route")

    # Session IDの確認
    if not session_id:
        raise HTTPException(
            status_code=401,
            detail="Session not found",
        )

    # Session取得
    pending_session = fetch_session(session_id)

    # MFA認証待ちSessionか確認
    if not isinstance(pending_session, PendingMfaSession):
        response.delete_cookie(
            key="session_id",
            path="/",
        )
        raise HTTPException(
            status_code=401,
            detail="Invalid MFA session",
        )

    client = get_admin_client()

    # ユーザー・ロック・病院の有効性を再確認
    user = fetch_user_for_mfa(client, pending_session.email)
    if not user or user.id != pending_session.user_id:
        delete_session(session_id)
        response.delete_cookie(
            key="session_id",
            path="/",
        )
        raise HTTPException(
            status_code=401,
            detail="Invalid MFA session",
        )

    hospital = fetch_hospital(client, user.hospital_id)

    try:
        check_user_active_transaction(user, hospital)
        resend_otp_transaction(client, user)

    except HTTPException as e:
        # ロック・ユーザー無効・病院無効（403）の場合はセッション破棄
        if e.status_code == 403:
            delete_session(session_id)
            response.delete_cookie(
                key="session_id",
                path="/",
            )
        raise

    except Exception as e:
        print("MFA resend failed:", e)
        # メール送信失敗などの場合は認証フローをリセット
        delete_session(session_id)
        response.delete_cookie(
            key="session_id",
            path="/",
        )
        raise HTTPException(
            status_code=503,
            detail="Unable to send verification code",
        )

    return {
        "success": True,
    }

# MFA認証
@app.post("/mfa/verify")
def verify_mfa_route(
    body: MfaVerifyRequest,
    response: Response,
    request: Request,
    session_id: str | None = Cookie(default=None),
):
    print("verify_mfa_route")

    # Session IDの確認
    if not session_id:
        raise HTTPException(
            status_code=401,
            detail="Session not found",
        )

    # PendingMfaSession取得
    pending_session = fetch_session(session_id)
    if not isinstance(pending_session, PendingMfaSession):
        raise HTTPException(
            status_code=401,
            detail="Invalid MFA session",
        )

    admin_client = get_admin_client()

    try:
        # 1. ユーザー・ロック・病院の有効性判定
        user = fetch_user_for_mfa(admin_client, pending_session.email)
        if not user or user.id != pending_session.user_id:
            raise HTTPException(
                status_code=401,
                detail="Invalid MFA session",
            )

        hospital = fetch_hospital(admin_client, user.hospital_id)
        check_user_active_transaction(user, hospital)

        # 2. OTP認証
        verify_otp_transaction(
                                client=admin_client,
                                user=user,
                                otp=body.otp,
        )

        # 3. Supabase Auth認証
        auth_session = verify_supa_auth_transaction(pending_session)

        # 4. 認証済みClient作成 & CurrentUser取得
        auth_client = get_auth_client(auth_session.access_token)
        current_user = fetch_current_user_transaction(
            auth_client,
            pending_session.user_id,
        )

        # 5. ログイン完全成功によりカウント・ロックをリセット
        update_otp_try_count(admin_client, user.id, 0)
        update_otp_lock(admin_client, user.id, None)

    except HTTPException as e:
        #OTP入力間違え時はsession破棄せずtryできるようにする
        if e.detail != "Invalid OTP":
            delete_session(session_id)
        raise
    except Exception:
        delete_session(session_id)
        raise

    # 6. BackendSession作成 & Session ID再発行
    backend_session = BackendSession(
        user_id=current_user.id,
        email=current_user.email,
        hospital_id=current_user.hospital_id,
        hospital_name=current_user.hospital_name,
        role=current_user.role,
        display_name=current_user.display_name,
        access_token=auth_session.access_token,
        refresh_token=auth_session.refresh_token,
        client=auth_client,
    )

    new_session_id = create_session(backend_session)
    delete_session(session_id)
    set_session_cookie(response, new_session_id)

    # 7. ログイン履歴保存
    try:
        ip_address, user_agent = get_ip_and_user_agent(request)
        add_user_login_history(
            client=admin_client,
            user_id=current_user.id,
            hospital_id=current_user.hospital_id,
            display_name=current_user.display_name,
            session_id=new_session_id,
            event_type="login",
            ip_address=ip_address,
            user_agent=user_agent,
        )
    except Exception as e:
        print("Failed to record login history:", e)

    return {
        "success": True,
    }

# MFAキャンセル
@app.post("/mfa/cancel")
def cancel_mfa_route(
    response: Response,
    session_id: str | None = Cookie(default=None),
):
    print("cancel_mfa_route")

    if session_id:
        pending_session = fetch_session(session_id)

        if isinstance(pending_session, PendingMfaSession):
            delete_session(session_id)

    response.delete_cookie(
        key="session_id",
        path="/",
    )

    return {
        "success": True,
    }

@app.post("/logout")
def logout_route(
    request: Request,
    response: Response,
    session_id: str | None = Cookie(default=None),
):
    if session_id:
        session = fetch_session(session_id)
        #logout時にaccess token期限切れでも履歴が残るように、admin clientを使う
        if isinstance(session, BackendSession):
            try:
                ip_address, user_agent = get_ip_and_user_agent(request)
                add_user_login_history(
                    client = get_admin_client(),
                    user_id=session.user_id,
                    hospital_id=session.hospital_id,
                    display_name=session.display_name,
                    session_id=session_id,
                    event_type="logout",
                    ip_address=ip_address,
                    user_agent=user_agent,
                )
            except Exception as e:
                print("Failed to record logout history:", e)

    return logout(
        response=response,
        session_id=session_id,
    )


#リロード時にcurrent user情報を再取得することでlogin状態が維持される
@app.get("/current-user")
def get_current_user(
    session: BackendSession = Depends(get_current_session),
):
    return {
        "id": session.user_id,
        "email": session.email,
        "display_name": session.display_name,
        "role": session.role,
        "hospital_id": session.hospital_id,
        "hospital_name": session.hospital_name,
       # "access_token": session.access_token,
    }


""" 
#frontendからrefresh tokenを呼ぶことは無い
@app.post("/refresh-token")
def refresh_token_route(session_id: str | None = Cookie(default=None),
):
    print("refresh_token_route")
    if not session_id:
        raise HTTPException(
                            status_code=401,
                            detail="Session not found"
        )

    try:
        response = refresh_token(session_id)
        return {
                "access_token":response.session.access_token,
        }
    except Exception as e:
        print("refresh failed", e)
        raise HTTPException(
                            status_code=401,
                            detail=str(e)
        ) 
"""

#招待用コードを作成し、メールを送信する
@app.post("/create-invite-code")
def create_invite_code_route(
    invite: CreateInviteCodeRequest,
    session: BackendSession = Depends(get_current_session),
):
    print("create_invite_code")

    check_permission(
        current_user=session,
        allowed_roles=["admin"],
    )

    return create_invite_code_transaction(
        client=session.client,
        invite=invite,
        hospital_id=session.hospital_id,
        created_by=session.user_id,
    )


#招待pageで招待者の情報を表示
@app.get("/invite-info/{code}")
def get_invite_info_route(
                            code:str,
                         ):
    client = get_admin_client()

    return get_invite_info_transaction(
                                        client,
                                        code
                                        )

#招待したユーザーをDB登録する
@app.post("/register")
def register(
                register:RegisterUserRequest,
            ):
    client = get_admin_client()

    return register_user_transaction(
                                    client,
                                    register,
                                    )

#first admin userをDB登録する
@app.post("/register-first-admin")
def register_first_admin_route(
                                register: RegisterUserRequest,
                              ):
    client = get_admin_client()

    return register_first_admin_transaction(
                                            client,
                                            register,
                                           )


@app.post("/invite-first-admin")
def invite_first_admin_route(
                            request: InviteFirstAdminRequest,
                            session: BackendSession = Depends(get_current_session),
                            ):

    check_permission(
                        current_user=session,
                        allowed_roles=["system_admin"]
                    )
    # ② 管理者権限でDB操作
    client = get_admin_client()

    return invite_first_admin_transaction(
                                            client,
                                            request=request,
                                            current_user_id=session.user_id,
                                         )

#リロードの際に必要なデータをDBからまとめて取得するAPI
#sessionから必要情報取得
@app.get("/init-dashboard")
def init_dashboard(
    session: BackendSession = Depends(get_current_session),
):
    #client = get_auth_client(session.access_token)
    #sessionから直接clientを取得
    client = session.client
    return fetch_init_dashboard(
                                client=client,
                                hospital_id=session.hospital_id,
    )


@app.get("/devices")
def get_devices(
    session: BackendSession = Depends(get_current_session),
):
    return fetch_devices(
                        client=session.client,
                        hospital_id=session.hospital_id,
    )

#機器アイコンの新規登録用のAPI
#websocket通知を追記
@app.post("/create-device-transaction")
async def create_device_transaction_route(
                                    body: AddDeviceRequest,
                                    session: BackendSession = Depends(get_current_session),
                                   ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )
    create_device_transaction(
                            client=session.client,
                            device=body,
                            hospital_id=session.hospital_id,
                            user_id=session.user_id,
                            status="stock",
                            action_type="create",
                            message="機器を新規登録"
                          )
    #websocket通知用
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "create_device"}
    )
    
#機器アイコンを削除するAPI
#websocket通知
@app.post("/delete-device-transaction")
async def delete_device_transaction_route(
    body: DeleteDeviceRequest,
    session: BackendSession = Depends(get_current_session),
):
    check_permission(
        current_user=session,
        allowed_roles=["admin"]
    )

    delete_device_transaction(
        client=session.client,
        device=body,
        hospital_id=session.hospital_id,
        user_id=session.user_id,
        action_type="delete",
        message="機器を削除"
    )

    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "delete_device"}
    )

@app.get("/stock-areas")
def get_stock_areas(
                    session: BackendSession = Depends(get_current_session),
):

    stock_areas = fetch_stock_areas(
                                    client=session.client,
                                    hospital_id=session.hospital_id
                                    )
    return stock_areas

@app.get("/wards")
def get_wards(
                    session: BackendSession = Depends(get_current_session),
):

    
    wards = fetch_wards(
                        client=session.client, 
                        hospital_id=session.hospital_id
                        )
    return wards

@app.post("/wards")
async def create_ward_route(
                        ward: AddWardRequest,
                        session: BackendSession = Depends(get_current_session),
                     ):
    
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )

    create_ward_transaction(
                            client=session.client, 
                            ward=ward,
                            hospital_id=session.hospital_id
                            )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_ward"}
    )

@app.post("/delete-ward")
async def delete_ward_route(
                        ward: DeleteWardRequest,
                        session: BackendSession = Depends(get_current_session),
                     ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )

    delete_ward_transaction(
                                client=session.client,
                                ward=ward,
                                hospital_id=session.hospital_id
                            )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_ward"}
    )

@app.post("/update-ward")
async def update_ward_route(
                        ward: UpdateWardRequest,
                        session: BackendSession = Depends(get_current_session),
                     ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )
    update_ward_transaction(
                                client=session.client, 
                                ward=ward,
                                hospital_id=session.hospital_id
                            )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_ward"}
    )
    
@app.post("/update-ward-display-order")
async def update_ward_display_order_route(
                                    wards: UpdateWardOrdersRequest,
                                    session: BackendSession = Depends(get_current_session),
):


    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )
    update_ward_display_order_transaction(
                                        client=session.client, 
                                        wards=wards,
                                        hospital_id=session.hospital_id
                                        )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_ward"}
    )

    return {
        "success": True
    }    

@app.get("/rooms")
def get_rooms(
                session: BackendSession = Depends(get_current_session),
                ):

    rooms = fetch_rooms(
                        client=session.client,
                        hospital_id=session.hospital_id
                        )
    return rooms

@app.post("/rooms")
async def create_room_route(
                        room:AddRoomRequest,
                        session: BackendSession = Depends(get_current_session),
                     ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )


    create_room_transaction(
                                client=session.client, 
                                room=room,
                                hospital_id=session.hospital_id
                            )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "update_room"}
    )

@app.post("/update-room")
async def update_room_route(
                        room: UpdateRoomRequest,
                        session: BackendSession = Depends(get_current_session),
):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )


    update_room_transaction(
                            client=session.client,
                            room=room,
                            hospital_id=session.hospital_id
                            )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "update_room"}
    )

@app.post("/update-room-patientname")
async def update_room_patientname_route(
                                    room: UpdateRoomPatientRequest,
                                    session: BackendSession = Depends(get_current_session),
                                    ):    
    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    update_room_patientname_transaction(
                                        client=session.client, 
                                        room=room,
                                        hospital_id=session.hospital_id,
                                        user_id=session.user_id
                                    )
    await connection_manager.broadcast_to_hospital(
                                        hospital_id=session.hospital_id,
                                        message={"type": "update_room"}
    )

@app.post("/delete-rooms-transaction")
async def delete_rooms_transaction_route(
                                    room: DeleteRoomsRequest,
                                    session: BackendSession = Depends(get_current_session),
                                    ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )
    delete_room_transaction(
                              client=session.client, 
                              room=room,
                              hospital_id=session.hospital_id
                           )
    await connection_manager.broadcast_to_hospital(
                                hospital_id=session.hospital_id,
                                message={"type": "update_room"}
    )

@app.get("/device-types")
def get_device_types(
                    session: BackendSession = Depends(get_current_session),
                    ):

    return fetch_device_types(
                            session.client,
                            session.hospital_id
                            )

@app.post("/device-types")
async def create_device_type_route(
                            device_type: AddDeviceTypeRequest,
                            session: BackendSession = Depends(get_current_session),
                            ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )


    create_device_type_transaction(
                                    session.client, 
                                    device_type,
                                    hospital_id=session.hospital_id
                                    )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_device_type"}
    )

@app.post("/update-device-type")
async def update_device_type_route(
                                device_type: UpdateDeviceTypeRequest,
                                session: BackendSession = Depends(get_current_session),
                            ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )
    update_device_type_transaction(
                                    session.client, 
                                    device_type,
                                    session.hospital_id
                                    )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_device_type"}
    )
#device typeの並び順
@app.post("/update-device-type-display-order")
async def update_device_type_display_order_route(
                            device_types: UpdateDeviceTypeOrdersRequest,
                            session: BackendSession = Depends(get_current_session),
):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
    )

    update_device_type_display_order_transaction(
                                                client=session.client,
                                                device_types=device_types,
                                                hospital_id=session.hospital_id
    )

    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device_type"}
    )

    return {
            "success": True
    }

@app.post("/delete-device-type")
async def delete_device_type_route(
                                device_type:DeleteDeviceTypeRequest,
                                session: BackendSession = Depends(get_current_session),
):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )


    try:
            delete_device_type_transaction(
                                                session.client,
                                                device_type,
                                                hospital_id=session.hospital_id
                                            )
            await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_device_type"}
    )
            return {"message": "機種を削除しました。"}

    except ValueError as e:
            raise HTTPException(
                                    status_code=400,
                                    detail=str(e)
                                )
    
@app.get("/device-models")
def get_device_models(
                        session: BackendSession = Depends(get_current_session),
                      ):
    return fetch_device_models(
                                client=session.client,
                                hospital_id=session.hospital_id
                                )

@app.post("/device-models")
async def create_device_model(
                            device_model: AddDeviceModelRequest,
                            session: BackendSession = Depends(get_current_session),
):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )

    create_device_model_transaction(
                                    session.client,
                                    device_model,
                                    session.hospital_id
                                    )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_device_model"}
    )    

@app.post("/delete-device-models")
async def delete_device_models_route(
                                device_model: DeleteDeviceModelsRequest,
                                session: BackendSession = Depends(get_current_session),
                              ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )
    try:
        delete_device_models_transaction(
                                    session.client,
                                    device_model,
                                    session.hospital_id
                                    )
        await connection_manager.broadcast_to_hospital(
                                        hospital_id=session.hospital_id,
                                        message={"type": "update_device_model"}
        )    

        return {"message": "機種を削除しました。"}

    except ValueError as e:
            raise HTTPException(
                                    status_code=400,
                                    detail=str(e)
                                )   

@app.post("/update-device-model")
async def update_device_model_route(
                                device_model: UpdateDeviceModelRequest,
                                session: BackendSession = Depends(get_current_session),

                              ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )


    update_device_model_transaction(
                                    session.client,
                                    device_model,
                                    session.hospital_id
                                    )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_device_model"}
    )    

@app.get("/tasks")
def get_tasks(
            session: BackendSession = Depends(get_current_session),
    ):

    tasks = fetch_maintenance_tasks(
                                    client=session.client, 
                                    hospital_id=session.hospital_id
                                    )

    return tasks

@app.post("/create-both-maintenance-task")
async def create_both_maintenance_task_route(
                                        task: CreateBothMaintenanceTaskRequest,
                                        session: BackendSession = Depends(get_current_session),
                                    ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin", "normal"]
                    )

    create_both_maintenance_task_transaction(
                                                        client=session.client,
                                                        device_id=task.device_id,
                                                        maintenance_type_id=task.maintenance_type_id,
                                                        hospital_id=session.hospital_id
                                                    )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )
@app.post("/complete_maintenance_task")
async def complete_maintenance_task_api(
                                    task: CompleteMaintenanceTaskRequest,
                                    session: BackendSession = Depends(get_current_session),
                                 ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    complete_maintenance_task_transaction(
                                                    client=session.client, 
                                                    task=task,
                                                    hospital_id=session.hospital_id,
                                                    user_id=session.user_id,
                                                    action_type="update",
                                                    message="maintenance task completed"
                                                )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )

@app.post("/update-maintenance-task-due-at")
async def update_maintenance_task_due_at_route(
                                        task: UpdateMaintenanceTaskDueAtRequest,
                                        session: BackendSession = Depends(get_current_session),
                                        ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    update_maintenance_task_due_at_transaction(
                                                        client=session.client, 
                                                        task=task,
                                                        hospital_id=session.hospital_id,
                                                        user_id=session.user_id,
                                                        action_type="update",
                                                        message="メンテナンス期限を変更"
                                                    )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )

@app.post("/cancel-maintenance-task")
async def cancel_maintenance_task_route(
                                    task: CancelMaintenanceTaskRequest,
                                    session: BackendSession = Depends(get_current_session),
                                    ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )
    cancel_maintenance_task_transaction(
                                                client=session.client, 
                                                task=task,
                                                hospital_id=session.hospital_id,
                                                user_id=session.user_id,
                                                action_type="update",
                                                message="メンテナンスタスクを中止"
                                            )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )


@app.get("/maintenance-types")
def get_maintenance_types(
                        session: BackendSession = Depends(get_current_session),
    ):


    return fetch_maintenance_types(
                                    session.client, 
                                    session.hospital_id
                                    )

@app.post("/maintenance-types")
async def create_maintenance_type_route(
                                maintenance_type: AddMaintenanceTypeRequest, 
                                session: BackendSession = Depends(get_current_session),
    ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )

    create_maintenance_type_transaction(
                                                session.client, 
                                                maintenance_type,
                                                session.hospital_id,
                                                session.user_id
                                          )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_maintenance_type"}
    )

@app.post("/update-maintenance-type")
async def update_maintenance_type_route(
                                maintenance_type: UpdateMaintenanceTypeRequest, 
                                session: BackendSession = Depends(get_current_session),
            ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )
    update_maintenance_type_transaction(
                                                session.client, 
                                                maintenance_type,
                                                session.hospital_id
                                              )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_maintenance_type"}
    )


@app.post("/delete-maintenance-types")
async def delete_maintenance_types_route(
                        maintenance_types: DeleteMaintenanceTypesRequest,
                        session: BackendSession = Depends(get_current_session),
    ):


    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )

    delete_maintenance_type_transaction(
                                                session.client, 
                                                maintenance_types,
                                                session.hospital_id
                                              )
    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_maintenance_type"}
    )

@app.get("/histories")
def get_histories(
                session: BackendSession = Depends(get_current_session),
                  ):
    histories = fetch_device_histories(
                                client=session.client,
                                hospital_id=session.hospital_id
                               )
    return histories

@app.get("/user-login-histories")
def get_user_login_histories(
    session: BackendSession = Depends(get_current_session),
):
    check_permission(
        current_user=session,
        allowed_roles=["admin"],
    )

    return fetch_user_login_histories(
        client=session.client,
        hospital_id=session.hospital_id,
    )


#stock_area追加用API
@app.post("/create-stock-area-transaction")
async def create_stock_area_transaction_route(
                                        stock_area: AddStockAreaRequest,
                                        session: BackendSession = Depends(get_current_session),
                                        ):
    check_permission(
                    current_user=session,
                    allowed_roles=["admin"]
                    )

    create_stock_area_transaction(
                                    client=session.client, 
                                    stock_area=stock_area,
                                    hospital_id=session.hospital_id
                                    )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_stock_area"}
    )

@app.post("/delete-stock-area-transaction")
async def delete_stock_area_transaction_route(
                                        stock_area: DeleteStockAreasRequest,
                                    session: BackendSession = Depends(get_current_session),
                                        ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )

    delete_stock_area_transaction(
                                    client=session.client,
                                    stock_area=stock_area,
                                    hospital_id=session.hospital_id
                                 )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_stock_area"}
    )


@app.post("/update-stock-area-transaction")
async def update_stock_area_transaction_route(
                                        stock_area: UpdateStockAreaRequest,
                                        session: BackendSession = Depends(get_current_session),
                                        ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )
    update_stock_area_transaction(
                                    client=session.client, 
                                    stock_area=stock_area,
                                    hospital_id=session.hospital_id
                                    )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_stock_area"}
    )

@app.get("/infection-types")
def get_infection_types(
                        session: BackendSession = Depends(get_current_session),
                       ):

    return fetch_infection_types(
                                session.client,
                                session.hospital_id
                                )


@app.post("/infection-types")
async def create_infection_type_route(
                                infection_type: AddInfectionTypeRequest,
                                session: BackendSession = Depends(get_current_session),
                               ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )

    create_infection_type_transaction(
                                        session.client,
                                        infection_type,
                                        session.hospital_id
                                     )
    await connection_manager.broadcast_to_hospital(
                                        hospital_id=session.hospital_id,
                                        message={"type": "update_infection_type"}
    )

@app.post("/update-infection-type")
async def update_infection_type_route(
                                    infection_type: UpdateInfectionTypeRequest,
                                    session: BackendSession = Depends(get_current_session),
                               ):


    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )


    update_infection_type_transaction(
                                        session.client,
                                        infection_type,
                                        session.hospital_id
                                     )
    await connection_manager.broadcast_to_hospital(
                    hospital_id=session.hospital_id,
                    message={"type": "update_infection_type"}
    )

@app.post("/delete-infection-types")
async def delete_infection_types_route(
                                    infection_type: DeleteInfectionTypesRequest,
                                    session: BackendSession = Depends(get_current_session),
                                ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )


    delete_infection_types_transaction(
                                        session.client,
                                        infection_type,
                                        session.hospital_id
                                      )
    await connection_manager.broadcast_to_hospital(
                        hospital_id=session.hospital_id,
                        message={"type": "update_infection_type"}
    )


@app.get("/room-infections")
def get_room_infections(
                                    session: BackendSession = Depends(get_current_session),
                       ):
    return fetch_room_infections(
                                session.client,
                                session.hospital_id
                                 )


@app.post("/room-infections")
async def create_room_infection_route(
                                room_infection: AddRoomInfectionRequest,
                                    session: BackendSession = Depends(get_current_session),
                               ):


    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )
    create_room_infection_transaction(
                                        session.client,
                                        room_infection,
                                        session.hospital_id
                                     )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "update_room_infection"}
    )


@app.post("/delete-room-infections")
async def delete_room_infections_route(
                                    room_infection: DeleteRoomInfectionsRequest,
                                    session: BackendSession = Depends(get_current_session),
                                ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    delete_room_infections_transaction(
                                        session.client, 
                                        room_infection,
                                        session.hospital_id
                                      )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "update_room_infection"}
    )

@app.post("/update-room-infections-transaction")
async def update_room_infections_route(
                    room_infection: UpdateRoomInfectionsRequest,
                    session: BackendSession = Depends(get_current_session),
):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    
    update_room_infections_transaction(
                                              session.client, 
                                              room_infection, 
                                              session.hospital_id
                                              )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "update_room_infection"}
    )


@app.post("/update-stock-area-display-order")
async def update_stock_area_display_order_route(
                                        stock_areas: UpdateStockAreaOrdersRequest,
                                        session: BackendSession = Depends(get_current_session),
                                        ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )


    update_stock_area_display_order_transaction(
                                            client=session.client,
                                            stock_areas=stock_areas,
                                            hospital_id=session.hospital_id
                                        )

    await connection_manager.broadcast_to_hospital(
                                    hospital_id=session.hospital_id,
                                    message={"type": "update_stock_area"}
    )

    return {
        "success": True
    }


@app.post("/update-management-number")
async def update_management_number_route(
                                     body: UpdateManagementNumberRequest,
                                    session: BackendSession = Depends(get_current_session),
                                   ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    update_management_number_transaction(
                                            client=session.client,
                                            device=body,
                                            hospital_id=session.hospital_id,
                                            user_id=session.user_id,
                                            action_type="update",
                                            message="管理番号を更新"
                                         )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )

@app.post("/update-serial-number")
async def update_serial_number_route(
                                 body: UpdateSerialNumberRequest,
                                    session: BackendSession = Depends(get_current_session),
                               
                               ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    update_serial_number_transaction(
                                        client=session.client,  
                                        device=body,
                                        hospital_id=session.hospital_id,
                                        user_id=session.user_id,
                                        action_type="update",
                                        message="シリアル番号を更新"
                                     )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )


@app.post("/update-note")
async def update_note_route(
                        body: UpdateNoteRequest,
                        session: BackendSession = Depends(get_current_session),
                      ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    update_note_transaction(
                              client=session.client,  
                              device=body,
                              hospital_id=session.hospital_id,
                              user_id=session.user_id,
                              action_type="update",
                              message="備考を更新"
                           )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )


@app.post("/update-device-rental-dates")
async def update_device_rental_dates_route(
                                    device: UpdateDeviceRentalDatesRequest,
                                    session: BackendSession = Depends(get_current_session),
                                    ):


    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    update_device_rental_dates_transaction(
                                            client=session.client,      
                                            device=device,
                                            hospital_id=session.hospital_id,
                                            user_id=session.user_id
                                           )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )


@app.post("/update-maintenance-dates")
async def update_maintenance_dates_route(
                                      device: UpdateMaintenanceDatesRequest,
                                    session: BackendSession = Depends(get_current_session),
                                  ):

    check_permission(
                    current_user=session,
                    allowed_roles=["admin","normal"]
                    )
    

    update_maintenance_dates_transaction(
                                        client=session.client,
                                        device=device,
                                        hospital_id=session.hospital_id,
                                        user_id=session.user_id,
                                        action_type="update",
                                        message="保守開始日変更"
                                        )
    
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )


@app.post("/start-maintenance")
async def start_maintenance_route(
                            body: StartMaintenanceRequest,
                            session: BackendSession = Depends(get_current_session),
                            ):


    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    start_maintenance_transaction(
                                    client=session.client, 
                                    device=body,
                                    hospital_id=session.hospital_id,
                                    user_id=session.user_id,
                                    action_type="update",
                                    message="保守開始"
                                 )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )


@app.post("/finish-maintenance")
async def finish_maintenance_route(
                            body: FinishMaintenanceRequest,
                            session: BackendSession = Depends(get_current_session),
                             ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    finish_maintenance_transaction(
                                     client=session.client, 
                                     device=body,
                                     hospital_id=session.hospital_id,
                                     user_id=session.user_id,
                                     action_type="update",
                                     message="保守終了"
                                  )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )


@app.post("/start-standby")
async def start_standby_route(
                        body: StartStandbyRequest,
                        session: BackendSession = Depends(get_current_session),
                        ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    start_standby_transaction(
                                client=session.client, 
                                device=body,
                                hospital_id=session.hospital_id,
                                user_id=session.user_id,
                                action_type="update",
                                message="スタンバイ開始"
                             )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )


@app.post("/finish-standby")
async def finish_standby_route(
                        body: FinishStandbyRequest,
                        session: BackendSession = Depends(get_current_session),
                         ):


    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )


    finish_standby_transaction(
                                 client=session.client, 
                                 device=body,
                                 hospital_id=session.hospital_id,
                                 user_id=session.user_id,
                                 action_type="update",
                                 message="スタンバイ終了"
                              )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "update_device"}
    )


@app.post("/move_stock_to_room")
async def move_stock_to_room_route(
                            device: MoveDeviceRequest,
                            room: UpdateRoomPatientRequest,
                            session: BackendSession = Depends(get_current_session),
                           ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )
    moved_device = move_stock_to_room_transaction(
                                                    client=session.client, 
                                                    device=device,
                                                    room=room,
                                                    hospital_id=session.hospital_id,
                                                    user_id=session.user_id,
                                                    status="room",
                                                    action_type="move",
                                                    message="stock to room"
                                                  )
    await connection_manager.broadcast_to_hospital(
                                                hospital_id=session.hospital_id,
                                                message={"type": "move_device"}
    )
    return moved_device


@app.post("/move_stock_to_stock")
async def move_stock_to_stock_route(
                                device: MoveDeviceRequest,
                                session: BackendSession = Depends(get_current_session),
                             ):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )
    moved_device = move_stock_to_stock_transaction(
                                                    client=session.client, 
                                                    device=device,
                                                    hospital_id=session.hospital_id,
                                                    user_id=session.user_id,
                                                    status="stock",
                                                    action_type="move",
                                                    message="stock to stock"
                                                  )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "move_device"}
    )

    return moved_device

@app.post("/move_room_to_stock")
async def move_room_to_stock_route(
                            device: MoveDeviceRequest,
                            room: ClearRoomPatientRequest,
                            session: BackendSession = Depends(get_current_session),
                            ):


    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    moved_device = move_room_to_stock_transaction(
                                                    client=session.client, 
                                                    device=device,
                                                    room=room,
                                                    hospital_id=session.hospital_id,
                                                    user_id=session.user_id,
                                                    patient_name=None,
                                                    status="stock",
                                                    action_type="move",
                                                    message="room to stock"
                                                  )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "move_device"}
    )
    return moved_device

@app.post("/move_room_to_room")
async def move_room_to_room_route(
                        device: MoveDeviceRequest,
                        pre_room: ClearRoomPatientRequest,
                        post_room: UpdateRoomPatientRequest,
                        session: BackendSession = Depends(get_current_session),
                    ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    moved_device=move_room_to_room_transaction(
                                            client=session.client, 
                                            device=device,
                                            pre_room=pre_room,
                                            post_room=post_room,
                                            hospital_id=session.hospital_id,
                                            user_id=session.user_id,
                                            pre_patient_name=None,
                                            status="room",
                                            action_type="move",
                                            message="room to room"
                                         )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "move_device"}
    )
    return moved_device

@app.post("/move_room_to_room_new_patient")
async def move_room_to_room_new_patient_route(
                                        device: MoveDeviceRequest,
                                        pre_room: ClearRoomPatientRequest,
                                        post_room: UpdateRoomPatientRequest,
                                        session: BackendSession = Depends(get_current_session),
                                       ):


    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    moved_device = move_room_to_room_new_patient_transaction(
                                                              client=session.client,  
                                                              device=device,
                                                              pre_room=pre_room,
                                                              post_room=post_room,
                                                              hospital_id=session.hospital_id,
                                                              user_id=session.user_id,
                                                              pre_patient_name=None,
                                                              management_number=None,
                                                              serial_number=None,
                                                              note=None,
                                                              status="room",
                                                              action_type="move",
                                                              message="room to room new patient"
                                                            )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "move_device"}
    )
    return moved_device

@app.get("/stock-last-updated")
def fetch_stock_last_updated_route(
                                    session: BackendSession = Depends(get_current_session),
                                    ):

    stock_updated_at=fetch_stock_last_updated(
                                            client=session.client,
                                            hospital_id=session.hospital_id
                                            )

    
    return {
        "updated_at": stock_updated_at,
    }

@app.get("/ward-last-updated")
def fetch_ward_last_updated_route(
                                    session: BackendSession = Depends(get_current_session),
                                    ):

    ward_updated_at=fetch_ward_last_updated(
                                            client=session.client,
                                            hospital_id=session.hospital_id
                                            )
    
    return {
        "updated_at": ward_updated_at,
    }





@app.post("/export-history-pdf")
async def export_history_pdf_route(
                        request: ExportHistoryPdfRequest,
                        session: BackendSession = Depends(get_current_session),
):
    hospital = fetch_hospital(
                            session.client,
                            session.hospital_id
                            )
    hospital_name = hospital["hospital_name"]
    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )
    # debug
    pdf_buffer = export_history_pdf_transaction(
                                                request.rows,
                                                hospital_name,
                                                show_patient_name=request.show_patient_name
                                                )

    return StreamingResponse(
                            pdf_buffer,
                            media_type="application/pdf",
                            headers={
                                    "Content-Disposition":
                                    "attachment; filename=histories.pdf"
                            }
    )

@app.post("/export-device-list-pdf")
async def export_device_list_pdf_route(
                                        request: DeviceListExportSchemaRequest,
                                        session: BackendSession = Depends(get_current_session),
):
    hospital = fetch_hospital(
                            session.client,
                            session.hospital_id
                            )
    hospital_name = hospital["hospital_name"]
    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    pdf_buffer = export_device_list_pdf_transaction(
                                                
                                                    request.rows,
                                                    hospital_name,
                                                    show_patient_name=request.show_patient_name
                                                   )

    return StreamingResponse(
                                pdf_buffer,
                                media_type="application/pdf",
                                headers={
                                            "Content-Disposition":
                                            "attachment; filename=device_list.pdf"
                                        }
                            )

@app.post("/export-inspection-pdf")
async def export_inspection_pdf_route(
                                        request: ExportInspectionPdfRequest,
                                        session: BackendSession = Depends(get_current_session),
                                    ):

    hospital = fetch_hospital(
                                session.client,
                                session.hospital_id
                            )

    hospital_name = hospital["hospital_name"]

    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    pdf_buffer = create_inspection_pdf_transaction(
                                                        request.rows,
                                                        hospital_name
                                                    )

    return StreamingResponse(
                                pdf_buffer,
                                media_type="application/pdf",
                                headers={
                                    "Content-Disposition":
                                    "attachment; filename=inspection_results.pdf"
                                }
                            )



@app.post("/export-device-list-csv")
def export_device_list_csv_route(
                                request: DeviceListExportSchemaRequest,
                                session: BackendSession = Depends(get_current_session),
):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    csv_buffer = export_device_list_csv_transaction(
                                                    request.rows,
                                                    show_patient_name=request.show_patient_name
                                                    )
    return StreamingResponse(
                            csv_buffer,
                            media_type="text/csv",
                            headers={
                                "Content-Disposition":"attachment; filename=device_list.csv"
                            }
    )

@app.post("/export-history-csv")
def export_history_csv_route(
                            request: ExportHistoryPdfRequest,
                            session: BackendSession = Depends(get_current_session),
):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin","normal"]
                    )

    csv_buffer = export_history_csv_transaction(
                                                request.rows,
                                                show_patient_name=request.show_patient_name
                                                )

    return StreamingResponse(
                            csv_buffer,
                            media_type="text/csv",
                            headers={
                                "Content-Disposition":
                                "attachment; filename=histories.csv"
                            }
    )

#病院一覧取得
@app.get("/fetch-hospital-management")
def fetch_hospital_management_route(
                                    session: BackendSession = Depends(get_current_session),
    ):
    check_permission(
                        current_user=session,
                        allowed_roles=["system_admin"]
                    )
    client = get_admin_client()
    return fetch_hospital_management_transaction(client)

@app.post("/create-hospital")
def create_hospital(
                        request: AddHospitalRequest,
                        session: BackendSession = Depends(get_current_session),
                        ):
    # System Adminのみ許可
    check_permission(
                        current_user=session,
                        allowed_roles=["system_admin"]
                    )
    client = get_admin_client()

    add_hospital(client=client, 
                 hospital=request)

    return {
        "success": True
    }



@app.post("/update-hospital")
def update_hospital_route(
                            request: UpdateHospitalRequest,
                            session: BackendSession = Depends(get_current_session),
                        ):
    check_permission(
                        current_user=session,
                        allowed_roles=["system_admin"]
                    )
    client = get_admin_client()

    update_hospital(client, 
                    hospital=request)

    return {
        "message": "Hospital updated successfully"
    }

#ユーザー一覧取得
@app.get("/fetch-user-management")
def fetch_user_management_route(
                        #auth_user_id: str = Depends(get_auth_user_id),
                        #authorization: str = Header(...),
                        session: BackendSession = Depends(get_current_session),

    ):

    #access_token = authorization.removeprefix("Bearer ").strip()
    client = get_admin_client()
    #current_user = fetch_current_user_transaction(client,auth_user_id)
    check_permission(
                        current_user=session,
                        allowed_roles=["system_admin"]
                    )

    return fetch_user_management_transaction(client)


#role,is activeを編集可能
@app.post("/update-user")
def update_user_route(
                    request: UpdateUserRequest,
                    session: BackendSession = Depends(get_current_session),
):
    #print("role =", session.role)
    check_permission(
                        current_user=session,
                        allowed_roles=["system_admin"]
                    )
    #service keyでDBアクセスできるclient
    client = get_admin_client()

    update_user_transaction(
        client = client,
        request=request,
        auth_user_id=session.user_id
    )


#アカウント情報編集用コード送信用
@app.post("/create-account-edit-code")
def create_account_edit_code(
                            session: BackendSession = Depends(get_current_session),
    ):

    return create_account_edit_code_transaction(session.client, 
                                                request=CreateAccountEditCodeRequest(
                                                                    user_id=session.user_id,
                                                                    email=session.email                                                        
                                                                    ),
                                                )
#codeの有効性を判定し、有効なcodeならuser情報を返す
@app.post("/verify-account-edit-code")
def verify_account_edit_code(
                                request: VerifyAccountEditCodeRequest,
                                session: BackendSession = Depends(get_current_session),
                            ):

    account_edit_code = verify_account_edit_code_transaction(
                                                            session.client, 
                                                            code=request.code
                                                            )

    user = fetch_current_user_transaction(
                                session.client, 
                                auth_user_id=account_edit_code["user_id"]
                             )
    return user


@app.post("/update-my-account")
def update_my_account(
                        request: UpdateMyAccountRequest,
                        session: BackendSession = Depends(get_current_session),

                    ):

    update_my_account_transaction(
                                session.client, 
                                request,
                                  )
    # Backend Sessionにも反映
    session.display_name = request.display_name
    return {"message": "success"}


#一覧取得
@app.get("/fetch-announcements")
def fetch_announcements_route(
        session: BackendSession = Depends(get_current_session),
):
    check_permission(
                    current_user=session,
                    allowed_roles=["system_admin"]
    )

    client = get_admin_client()

    return fetch_announcements_transaction(client)


#announce新規作成
@app.post("/create-announcement")
async def create_announcement_route(
                            request: AddAnnouncementRequest,
                            session: BackendSession = Depends(get_current_session),
):
    check_permission(
                    current_user=session,
                    allowed_roles=["system_admin"]
    )
    #管理者権限でDB操作
    client = get_admin_client()
    create_announcement_transaction(client,request)

    # WebSocket通知
    for hospital_id in set(request.hospital_ids):
        await connection_manager.broadcast_to_hospital(
            hospital_id=hospital_id,
            message={"type": "update_announcement"}
        )    

#announce編集更新
@app.post("/update-announcement")
async def update_announcement_route(
                                    request: UpdateAnnouncementRequest,
                                    session: BackendSession = Depends(get_current_session),
):
    check_permission(
                    current_user=session,
                    allowed_roles=["system_admin"]
    )
    #管理者権限でDB操作
    client = get_admin_client()

    # 更新前の配信先病院を取得
    old_hospitals = fetch_announcement_hospitals(
                                                client,
                                                request.id
    )

    old_hospital_ids = {
                        hospital["hospital_id"]
                        for hospital in old_hospitals
    }

    # お知らせを更新
    update_announcement_transaction(
                                    client,
                                    request
    )

    # 更新前と更新後の配信先を統合
    #| はPythonの集合（set）の和集合演算子。重複する病院IDを自動的に除外できる。
    hospital_ids = old_hospital_ids | set(request.hospital_ids)

    # WebSocket通知
    for hospital_id in hospital_ids:
        await connection_manager.broadcast_to_hospital(
                                                hospital_id=hospital_id,
                                                message={"type": "update_announcement"}
        )



#dashboardお知らせ表示用
@app.post("/fetch-active-announcements")
def fetch_active_announcements_route(
                                    session: BackendSession = Depends(get_current_session),
                                    ):
    hospital_id=session.hospital_id
    return fetch_active_announcements_transaction(
                                                    session.client, 
                                                    hospital_id
                                                )
#hospital-settings
@app.get("/hospital-settings")
def get_hospital_settings(
                        session: BackendSession = Depends(get_current_session),
                         ):
    #print("role =", session.role)
    #print("hospital_id =", session.hospital_id)
    return fetch_hospital_settings_transaction(
                                                session.client, 
                                                session.hospital_id
                                              )

@app.post("/update-hospital-settings")
async def update_hospital_settings_route(
                                        hospital_settings: UpdateHospitalSettingsRequest,
                                        session: BackendSession = Depends(get_current_session),
                                  ):
    check_permission(
                        current_user=session,
                        allowed_roles=["admin"]
                    )
    update_hospital_settings_transaction(
                                                    session.client, 
                                                    hospital_settings,
                                                    session.hospital_id
                                               )
    await connection_manager.broadcast_to_hospital(
                                                    hospital_id=session.hospital_id,
                                                    message={"type": "update_hospital_setting"}
    )


@app.get("/ward-infections")
def get_ward_infections(
                        session: BackendSession = Depends(get_current_session),
):


    return fetch_ward_infections(
                                    session.client, 
                                    session.hospital_id
                                )

@app.post("/ward-infections")
async def create_ward_infection_route(
                                ward_infection: AddWardInfectionRequest,
                                session: BackendSession = Depends(get_current_session),
):

    check_permission(
                    current_user=session,
                    allowed_roles=["admin", "normal"]
    )

    create_ward_infection_transaction(
                                            session.client, 
                                            ward_infection,
                                            session.hospital_id
    )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "update_ward"}
    )

@app.post("/delete-ward-infections")
async def delete_ward_infections_route(
                        ward_infection: DeleteWardInfectionsRequest,
                        session: BackendSession = Depends(get_current_session),
):


    check_permission(
        current_user=session,
        allowed_roles=["admin", "normal"]
    )

    delete_ward_infections_transaction(
                                        session.client, 
                                        ward_infection,
                                        session.hospital_id
    )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "update_ward"}
    )
@app.post("/update-ward-infections-transaction")
async def update_ward_infections_route(
                                        ward_infection: UpdateWardInfectionsRequest,
                                        session: BackendSession = Depends(get_current_session),
):

    check_permission(
                        current_user=session,
                        allowed_roles=["admin", "normal"]
                    )

    update_ward_infections_transaction(
                                            session.client, 
                                            ward_infection,
                                            session.hospital_id
    )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "update_ward"}
    )

@app.post("/update-ward-info")
async def update_ward_info(
                        ward: UpdateWardInfoRequest,
                        session: BackendSession = Depends(get_current_session),
):

    update_ward_info_transaction(
                                        client=session.client, 
                                        ward=ward,
                                        hospital_id=session.hospital_id,
    )
    await connection_manager.broadcast_to_hospital(
        hospital_id=session.hospital_id,
        message={"type": "update_ward"}
    )


# パスワードリセット申請
@app.post("/password-reset-request")
def create_password_reset_request_route(
                                request: CreatePasswordResetRequest,
                                response: Response,
):

    print("create_password_reset_request_route")

    # Transaction実行
    result = create_password_reset_request_transaction(email=request.email)

    # reset_tokenをHttpOnly Cookieに保存
    if APP_ENV == "development":
        response.set_cookie(
            key="reset_token",
            value=result["reset_token"],
            max_age=1800,
            httponly=True,
            secure=False,
            samesite="lax",
            path="/",
        )
    else:
        response.set_cookie(
            key="reset_token",
            value=result["reset_token"],
            max_age=1800,
            httponly=True,
            secure=True,
            samesite="none",
            path="/",
        )

    return {
        "success": True,
        "message": "本人確認メールを送信しました"
    }


# 本人確認し認証後にパスワード変更メール送信用
@app.post("/send-password-reset-mail")
def send_password_reset_mail_route(reset_token: str | None = Cookie(default=None),
                                   ):
    print("send_password_reset_mail_route")

    # reset_tokenの存在確認
    if not reset_token:
        raise HTTPException(status_code=400, detail="本人確認の有効期限が切れています")

    # Transaction実行
    client = get_admin_client()
    result = send_password_reset_mail_transaction(client=client, reset_token=reset_token)

    if not result:
        raise HTTPException(status_code=400, detail="本人確認に失敗しました")

    return {
        "success": True,
        **result
    }


# パスワード変更実行時に呼ぶAPI
@app.post("/update-password-reset")
def update_password_reset_route(
    request: UpdatePasswordResetRequest,
    response: Response,
    reset_token: str | None = Cookie(default=None)
):
    print("update_password_reset_route")

    if not reset_token:
        raise HTTPException(
            status_code=400,
            detail="本人確認の有効期限が切れています"
        )

    client = get_admin_client()

    result = update_password_reset_transaction(
        client=client,
        reset_token=reset_token,
        code=request.code,
        new_password=request.new_password
    )

    if not result:
        raise HTTPException(
            status_code=400,
            detail="パスワード変更に失敗しました"
        )

    response.delete_cookie(
        key="reset_token",
        path="/",
        httponly=True,
        secure=APP_ENV != "development",
        samesite="lax" if APP_ENV == "development" else "none"
    )

    return {
        "success": True,
        **result
    }


# パスワード変更ページ初期化
@app.get("/init-password-reset-page")
def init_password_reset_page_route(
    code: str,
    reset_token: str | None = Cookie(default=None)
):
    print("init_password_reset_page_route")

    if not reset_token:
        raise HTTPException(
            status_code=400,
            detail="本人確認の有効期限が切れています"
        )

    client = get_admin_client()

    result = init_password_reset_page_transaction(
        client=client,
        reset_token=reset_token,
        code=code
    )

    if not result:
        raise HTTPException(
            status_code=400,
            detail="パスワード変更ページの認証に失敗しました"
        )

    return {
        "success": True,
        **result
    }
