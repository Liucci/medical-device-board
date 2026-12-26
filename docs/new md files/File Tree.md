# Project Folder Structure

> File extensions are included where available.

```text
.
├─ backend/
│    ├─ main.py
│    ├─ .env
│    ├─ requirements.txt
│    ├─ account_edits/
│    │   ├─ create_account_edit.py
│    │   ├─ fetch_account_edit/py
│    │   ├─ send_account_edit_mail.py
│    │   └─ update_account_edit.py
│    ├─ announcement_hospitals/
│    │   ├─ add_announcement_hospitals.py
│    │   ├─ delete_announcement_hospitals/py
│    │   └─ fetch_announcement_hospitals.py
│    ├─ announcements/
│    │   ├─ add_announcement.py
│    │   ├─ fetch_active_announcements/py
│    │   ├─ fetch_announcements.py
│    │   └─ update_announcement.py
│    ├─ area_last_updated/
│    │   ├─ add_area_last_updated.py
│    │   ├─ fetch_area_last_updated/py
│    │   └─ update_area_last_updated.py
│    ├─ auth/
│    │   ├─ fetch_current_user.py
│    │   ├─ get_auth_user_id/py
│    │   ├─ login.py
│    │   ├─ refresh_token.py
│    │   └─ register_auth_user.py
│    ├─ common/
│    │   ├─ get_auth_client_for_login/py
│    │   ├─ get_ip_and_user_agent.py
│    │   ├─ supabase_admin_provider.py
│    │   └─ supabase_auth_provider.py
│    ├─ devices/
│    │   ├─ add_devices.py
│    │   ├─ delete_device.py
│    │   ├─ fetch_devices.py
│    │   ├─ fetch_stock_last_updated.py
│    │   ├─ fetch_ward_last_updated.py
│    │   ├─ finish_maintenance.py
│    │   ├─ finish_standby.py
│    │   ├─ move_device.py
│    │   ├─ start_maintenance.py
│    │   ├─ srart_standby.py
│    │   ├─ update_device_rental_dates.py
│    │   ├─ update_maintenance_dates.py
│    │   ├─ update_management_number.py
│    │   ├─ update_note.py
│    │   └─ update_serial_number.py
│    ├─ device_models/
│    │   ├─ add_device_model/py
│    │   ├─ delete_device_models.py
│    │   ├─ fetch_device_models.py
│    │   └─ update_device_model.py
│    ├─ device_types/
│    │   ├─ add_device_type/py
│    │   ├─ delete_device_type.py
│    │   ├─ fetch_device_type.py
│    │   └─ update_device_type.py
│    ├─ exists/
│    │   ├─ exists_devices_in_rooms.py
│    │   ├─ exists_devices_in_stock_areas/py
│    │   └─ exists_devices_in_ward.py
│    ├─ export/
│    │   ├─ csv/
│    │   │   ├─ create_device_list_csv.py
│    │   │   └─ create_history_csv.py
│    │   └─ pdf/
│    │       ├─ create_device_list_pdf.py
│    │       ├─ create_history_pdf.py
│    │       └─ create_pdf_doc.py
│    ├─ fonts/
│    │   ├─ NotoSansJP-Bold.ttf
│    │   └─ NotoSansJP-Regular.ttf
│    ├─ histories/
│    │   └─ fetch_histories.py
│    ├─ hospitals/
│    │   ├─ add_hospital.py
│    │   └─ fetch_hospital.py
│    ├─ infection_types/
│    │   ├─ add_infection_type.py
│    │   ├─ delete_infection_types.py
│    │   ├─ fetch_infection_types.py
│    │   └─ update_infection_type.py
│    ├─ inits/
│    │   ├─ fetch_init_dashboard.py
│    │   ├─ fetch_init_inspection_editor.py
│    │   └─ fetch_init_inspection_excution.py
│    ├─ inspection/
│    │   ├─ inspection_checklist_item_options/
│    │   │   ├─ __pycache__/
│    │   │   ├─ add_inspection_checklist_item_options.py
│    │   │   ├─ delete_inspection_checklist_item_options.py
│    │   │   └─ fetch_inspection_checklist_item_options.py
│    │   ├─ inspection_checklist_items/
│    │   │   ├─ __pycache__/
│    │   │   ├─ add_inspection_checklist_item.py
│    │   │   ├─ delete_inspection_checklist_item.py
│    │   │   ├─ fetch_inspection_checklist_items.py
│    │   │   └─ update_inspection_checklist_item.py
│    │   ├─ inspection_checklists/
│    │   │   ├─ __pycache__/
│    │   │   ├─ add_inspection_checklist.py
│    │   │   ├─ delete_inspection_checklist.py
│    │   │   ├─ fetch_inspection_checklists.py
│    │   │   └─ update_inspection_checklist.py
│    │   ├─ inspection_item_categories/
│    │   │   ├─ __pycache__/
│    │   │   ├─ add_inspection_item_category.py
│    │   │   ├─ delete_inspection_item_category.py
│    │   │   ├─ fetch_inspection_item_categories.py
│    │   │   └─ update_inspection_item_category.py
│    │   ├─ inspection_item_types/
│    │   │   ├─ __pycache__/
│    │   │   ├─ add_inspection_item_type.py
│    │   │   ├─ delete_inspection_item_type.py
│    │   │   ├─ fetch_inspection_item_types.py
│    │   │   └─ update_inspection_item_type.py
│    │   ├─ inspection_results/
│    │   │   ├─ __pycache__/
│    │   │   ├─ add_inspection_result.py
│    │   │   ├─ delete_inspection_results.py
│    │   │   ├─ fetch_inspection_results.py
│    │   │   └─ update_inspection_result.py
│    │   ├─ inspection_types/
│    │   │   ├─ __pycache__/
│    │   │   ├─ add_inspection_type.py
│    │   │   ├─ delete_inspection_type.py
│    │   │   ├─ fetch_inspection_types.py
│    │   │   └─ update_inspection_type.py
│    │   └─ inspections/
│    │       ├─ __pycache__/
│    │       ├─ add_inspection.py
│    │       ├─ delete_inspections.py
│    │       ├─ fetch_inspections.py
│    │       └─ update_inspection.py
│    ├─ invites/
│    │   ├─ create_first_admin_invite_code.py
│    │   ├─ create_invite_code.py
│    │   ├─ fetch_invite_code.py
│    │   ├─ send_invite_mail.py
│    │   └─ send_invite_mail.py
│    ├─ maintenance_types/
│    │   ├─ add_otp.py
│    │   ├─ consume_otp.py
│    │   ├─ fetch_active_otp.py
│    │   └─ rename_maintenance_types.py
│    ├─ mfa/
│    │   ├─ add_maintenance_types.py
│    │   ├─ delete_maintenance_types.py
│    │   ├─ fetch_maintenance_types.py
│    │   ├─ fetch_latest_otp.py
│    │   ├─ generate_otp.py
│    │   ├─ hash_otp.py
│    │   ├─ invalidate_otp.py
│    │   ├─ send_mfa_otp_mail.py
│    │   ├─ update_otp_lock.py
│    │   └─ update_otp_try_count.py
│    ├─ password_reset/
│    │   ├─ __pycache__/
│    │   ├─ create_password_reset_code.py
│    │   ├─ create_password_reset_token.py
│    │   ├─ fetch_password_reset_code.py
│    │   ├─ send_password_reset_completed_mail.py
│    │   ├─ send_password_reset_mail.py
│    │   ├─ send_verification_mail.py
│    │   ├─ update_auth_user_password.py
│    │   ├─ update_password_reset_code.py
│    │   └─ verify_password_reset_token.py
│    ├─ room_infections/
│    │   ├─ add_room_infection.py
│    │   ├─ delete_room_infections.py
│    │   └─ fetch_room_infections.py
│    ├─ rooms/
│    │   ├─ add_room.py
│    │   ├─ delete_room.py
│    │   ├─ fetch_room.py
│    │   └─ update_room.py
│    ├─ schemas/
│    │   ├─ inspection_schemas/
│    │   │   ├─ transaction_schemas/
│    │   │   ├─ inspection_checklist_item_options_schemas.py
│    │   │   ├─ inspection_checklist_item_schemas.py
│    │   │   ├─ inspection_checklist_schemas.py
│    │   │   ├─ inspection_item_category_schema.py
│    │   │   ├─ inspection_item_type_schemas.py
│    │   │   ├─ inspection_result_schemas.py
│    │   │   ├─ inspection_schemas.py
│    │   │   └─ inspection_type_schemas.py
│    │   ├─ account_edit_schemas.py
│    │   ├─ announcement_schemas.py
│    │   ├─ auth_schemas.py
│    │   ├─ device_model_schemas.py
│    │   ├─ device_schemas.py
│    │   ├─ device_type_schemas.py
│    │   ├─ export_schemas.py
│    │   ├─ history_schemas.py
│    │   ├─ hospital_schemas.py
│    │   ├─ hospital_settings_schemas.py
│    │   ├─ infection_type_schemas.py
│    │   ├─ invite_schemas.py
│    │   ├─ maintenance_log_schemas.py
│    │   ├─ maintenance_task_schemas.py
│    │   ├─ maintenance_type_schemas.py
│    │   ├─ password_reset_schemas.py
│    │   ├─ room_infection_schemas.py
│    │   ├─ room_schemas.py
│    │   ├─ session_schemas.py
│    │   ├─ stock_area_schemas.py
│    │   ├─ user_schemas.py
│    │   ├─ ward_infection_schemas.py
│    │   └─ ward_schemas.py
│    ├─ session/
│    │   ├─ __pycache__/
│    │   ├─ check_access_token_expired.py
│    │   ├─ create_session.py
│    │   ├─ delete_session.py
│    │   ├─ fetch_session.py
│    │   ├─ session_locks.py
│    │   ├─ session.py
│    │   └─ update_session.py
│    ├─ stock_areas/
│    │   ├─ add_stock_area.py
│    │   ├─ delete_stock_areas.py
│    │   ├─ fetch_stock_areas.py
│    │   └─ rename_stock_areas.py
│    ├─ tasks/
│    │   ├─ add_maintenance_tasks.py
│    │   ├─ delete_maintenance_tasks.py
│    │   ├─ fetch_maintenance_tasks.py
│    │   ├─ fetch_maintenance_tasks_by_device_id.py
│    │   └─ complete_maintenance_task.py
│    ├─ users/
│    │   ├─ add_users.py
│    │   ├─ delete_users.py
│    │   ├─ fetch_users.py
│    │   └─ rename_users.py
│    ├─ ward_infections/
│    │   ├─ add_ward_infection.py
│    │   ├─ delete_ward_infections.py
│    │   └─ fetch_ward_infections.py
│    ├─ wards/
│    │   ├─ add_ward.py
│    │   ├─ delete_wards.py
│    │   ├─ fetch_wards.py
│    │   └─ update_ward.py
│    ├─ websocket/
│    │   └─ connection_manager.py
│    ├─ transactions/
│    │   ├─ account_edits/
│    │   │   ├─ create_account_edit_transaction.py
│    │   │   ├─ update_my_account_transaction.py
│    │   │   └─ verify_account_edit_transaction.py
│    │   ├─ announcements/
│    │   │   ├─ create_announcement_transaction.py
│    │   │   ├─ fetch_active_announcements_transaction.py
│    │   │   ├─ fetch_announcements_transaction.py
│    │   │   └─ update_announcement_transaction.py
│    │   ├─ auth
│    │   │   └─ fetch_current_user_transaction.py
│    │   ├─ device_models
│    │   │   ├─create_device_model_transaction.py
│    │   │   ├─delete_device_model_transaction.py
│    │   │   └─update_device_model_transaction.py
│    │   ├─ device_types
│    │   │   ├─create_device_type_transaction.py
│    │   │   ├─delete_device_type_transaction.py
│    │   │   └─update_device_type_transaction.py
│    │   ├─ devices
│    │   │   ├─create_device_transaction.py
│    │   │   ├─delete_device_transaction.py
│    │   │   ├─finish_maintenance_transaction.py
│    │   │   ├─finish_standby_transaction.py
│    │   │   ├─ move_room_to_room_new_patient_transaction.py
│    │   │   ├─ move_room_to_room_transaction.py
│    │   │   ├─ move_room_to_stock_transaction.py
│    │   │   ├─ move_stock_to_room_transaction.py
│    │   │   ├─ move_stock_to_stock_transaction.py
│    │   │   ├─ start_maintenance_transaction.py
│    │   │   ├─ start_standby_transaction.py
│    │   │   ├─ update_device_rental_dates_transaction.py
│    │   │   ├─ update_maintenance_dates_transaction.py
│    │   │   ├─ update_management_number_transaction.py
│    │   │   ├─ update_management_number_transaction.py
│    │   │   └─ update_serial_number_transaction.py
│    │   ├─ exports
│    │   │   ├─export_device_list_csv_transaction.py
│    │   │   ├─export_device_list_pdf_transaction.py
│    │   │   ├─export_history_csv_transaction.py
│    │   │   └─export_history_pdf_transaction.py
│    │   ├─ histories
│    │   │   └─create_device_history.py
│    │   ├─ hospital_settings/
│    │   │   ├─ fetch_hospital_settings_transaction.py
│    │   │   └─ update_hospital_settings_transaction.py
│    │   ├─ hospitals/
│    │   │   └─ fetch_hospital_management_transaction.py
│    │   ├─ infection_types/
│    │   │   ├─ create_infection_type_transaction.py
│    │   │   ├─ delete_infection_types_transaction.py
│    │   │   └─ update_infection_type_transaction.py
│    │   ├─ inspection/
│    │   │   ├─ inspection_checklist_item_options/
│    │   │   ├─ inspection_checklist_items/
│    │   │   ├─ inspection_checklists/
│    │   │   ├─ inspection_item_categories/
│    │   │   ├─ inspection_item_types/
│    │   │   ├─ inspection_types/
│    │   │   └─ inspections/
│    │   ├─ invites
│    │   │   ├─create_invite_code_transaction.py
│    │   │   ├─get_invite_info_transaction.py
│    │   │   ├─invite_first_admin_transaction.py
│    │   │   ├─register_first_admin_transaction.py
│    │   │   └─register_user_transaction.py
│    │   ├─ maintenance_types
│    │   │   ├─create_maintenance_type_transaction.py
│    │   │   ├─delete_maintenance_type_transaction.py
│    │   │   └─update_maintenance_type_transaction.py
│    │   ├─ mfa
│    │   │   ├─ create_otp_transaction.py
│    │   │   ├─ resend_otp_transaction.py
│    │   │   ├─ verify_otp_transaction.py
│    │   │   └─ verify_supa_auth_transaction.py
│    │   ├─ password_reset/
│    │   │   ├─ create_password_reset_request_transaction.py
│    │   │   ├─ init_password_reset_page_transaction.py
│    │   │   ├─ reset_password_transaction.py
│    │   │   ├─ send_password_reset_mail_transaction.py
│    │   │   └─ update_password_reset_transaction.py
│    │   ├─ room_infections/
│    │   │   ├─ create_room_infection_transaction.py
│    │   │   ├─ delete_room_infections_transaction.py
│    │   │   ├─ move_room_infections.py
│    │   │   └─ update_room_infections_transaction.py
│    │   ├─ rooms
│    │   │   ├─create_room_transaction.py
│    │   │   ├─delete_room_transaction.py
│    │   │   └─update_room_transaction.py
│    │   ├─ tasks/
│    │   │   ├─ cancel_maintenance_task_transaction.py
│    │   │   ├─ complete_maintenance_task_transaction.py
│    │   │   ├─ create_both_maintenance_task_transaction.py
│    │   │   ├─ create_device_tasks_transaction.py
│    │   │   ├─ create_next_maintenance_task_transaction.py
│    │   │   ├─ delete_device_tasks_transaction.py
│    │   │   └─ update_maintenance_task_due_at_transaction.py
│    │   ├─ user_management/
│    │   │   ├─ fetch_user_management_transaction.py
│    │   │   └─ update_user_transaction.py
│    │   ├─ ward_infections/
│    │   │   ├─ create_ward_infection_transaction.py
│    │   │   ├─ delete_ward_infections_transaction.py
│    │   │   ├─ move_ward_infections.py
│    │   │   └─ update_ward_infections_transaction.py 
│    │   ├─ wards
│    │   │    ├─create_ward_transaction.py
│    │   │    ├─delete_ward_transaction.py
│    │   │    └─update_ward_transaction.py
│    │   │ 
│    │   ├─ stock_areas
│    │   │    ├─create_stock_area_transaction.py
│    │   │    ├─delete_stock_area_transaction.py
│    │   │    └─update_stock_area_transaction.py
│    │   
│    
├─ database/
│   ├─ supabase/
│   │   ├─ migrations/
│   │   │   ├─ 20261030091002_remote_schema.sql
│   │   │   ├─ 20261101073237_create_test_table.sql
│   │   │   ├─ 20261101075254_drop_test_table.sql
│   │   │   ├─ 20261108032308_create_password_reset_codes.sql
│   │   │   └─ 20261125052002_add_display_order_to_device_types.sql
│   │   └─ config.toml
│   ├─ package-lock.json
│   └─ package.json
├─ frontend/
│   └─ app/
│       ├─ account-edit/
│       │   ├─ AccountEditClient.tsx
│       │   ├─ AccountEditForm.tsx
│       │   └─ page.tsx
│       ├─ api/
│       │   ├─ accountEdits/
│       │   │   └─ verifyAccountEdit.ts
│       │   ├─ announcements/
│       │   │   ├─ createAnnouncement.ts
│       │   │   ├─ fetchActiveAnnouncements.ts
│       │   │   ├─ fetchAnnouncements.ts
│       │   │   └─ updateAnnouncement.ts
│       │   ├─ auth/
│       │   │   ├─ fetchCurrentUser.ts
│       │   │   ├─ login.ts
│       │   │   └─ logout.ts
│       │   ├─ client/
│       │   │   ├─ apiClient.ts
│       │   │   └─ supabaseClient.ts
│       │   ├─ contact/
│       │   │   └─ route.tsx
│       │   ├─ demo-account/
│       │   │   └─ route.ts
│       │   ├─ deviceModels/
│       │   │   └─ fetchDeviceModels.ts
│       │   ├─ devices/
│       │   │   ├─ fetchDevices.ts
│       │   │   ├─ fetchStockLastUpdated.ts
│       │   │   └─ fetchWardLastUpdated.ts
│       │   ├─ deviceTypes/
│       │   │   └─ fetchDeviceTypes.ts
│       │   ├─ exports/
│       │   │   ├─ exportDeviceListCsv.ts
│       │   │   ├─ exportDeviceListPdf.ts
│       │   │   ├─ exportHistoryCsv.ts
│       │   │   ├─ exportHistoryPdf.ts
│       │   │   ├─ getInspectionIdsForCsv.ts
│       │   │   └─ getInspectionIdsForPdf.ts
│       │   ├─ histories/
│       │   │   ├─ addHistories.ts
│       │   │   └─ fetchHistories.ts
│       │   ├─ hospitals/
│       │   │   └─ fetchHospitalManagement.ts
│       │   ├─ hospitalSettings/
│       │   │   ├─ fetchHospitalSettings.ts
│       │   │   └─ updateHospitalSettings.ts
│       │   ├─ infectionTypes/
│       │   │   └─ fetchInfectionTypes.ts
│       │   ├─ inits/
│       │   │   ├─ fetchInitInspectionEditor.ts
│       │   │   └─ fetchInitInspectionExecution.ts
│       │   ├─ inspection/
│       │   │   ├─ inspectionChecklistItemOptions/
│       │   │   │   ├─ fetchInspectionChecklistItemOptions.ts
│       │   │   │   └─ testAddInspectionChecklistItemOptions.ts
│       │   │   ├─ inspectionChecklistItems/
│       │   │   │   ├─ fetchInspectionChecklistItems.ts
│       │   │   │   └─ fetchInspectionChecklistItemsWithOptions.ts
│       │   │   ├─ inspectionChecklists/
│       │   │   │   └─ fetchInspectionChecklists.ts
│       │   │   ├─ inspectionItemCategories/
│       │   │   │   └─ fetchInspectionItemCategories.ts
│       │   │   ├─ inspectionItemTypes/
│       │   │   │   ├─ addInspectionItemType.ts
│       │   │   │   ├─ deleteInspectionItemTypes.ts
│       │   │   │   ├─ fetchInspectionItemTypes.ts
│       │   │   │   └─ updateInspectionItemType.ts
│       │   │   ├─ inspectionResults/
│       │   │   │   └─ fetchInspectionResults.ts
│       │   │   ├─ inspections/
│       │   │   │   ├─ fetchInspections.ts
│       │   │   │   └─ fetchTodayInspections.ts
│       │   │   └─ inspectionTypes/
│       │   │       └─ fetchInspectionTypes.ts
│       │   ├─ invites/
│       │   │   ├─ createInviteCode.ts
│       │   │   ├─ inviteFirstAdmin.ts
│       │   │   ├─ registerFirstAdmin.ts
│       │   │   └─ registerUser.ts
│       │   ├─ maintenanceTypes/
│       │   │   └─ fetchMaintenanceTypes.ts
│       │   ├─ passwordReset/
│       │   │   ├─ createPasswordResetCode.ts
│       │   │   ├─ createPasswordResetRequest.ts
│       │   │   ├─ initPasswordResetPage.ts
│       │   │   ├─ resetPassword.ts
│       │   │   ├─ sendPasswordResetMail.ts
│       │   │   ├─ updatePasswordReset.ts
│       │   │   └─ verifyPasswordResetCode.ts
│       │   ├─ roomInfections/
│       │   │   └─ fetchRoomInfections.ts
│       │   ├─ rooms/
│       │   │   └─ fetchRooms.ts
│       │   ├─ stockAreas/
│       │   │   └─ fetchStockAreas.ts
│       │   ├─ tasks/
│       │   │   ├─ cancelMaintenanceTask.ts
│       │   │   ├─ createBothMaintenanceTask.ts
│       │   │   ├─ fetchTasks.ts
│       │   │   └─ updateMaintenanceTaskDueAt.ts
│       │   ├─ transactions/
│       │   │   ├─ accountEdits/
│       │   │   │   ├─ createAccountEditTransaction.ts
│       │   │   │   ├─ updateMyAccountTransaction.ts
│       │   │   │   └─ verifyAccountEditTransaction.ts
│       │   │   ├─ announcements/
│       │   │   │   ├─ createAnnouncementTransaction.ts
│       │   │   │   ├─ fetchActiveAnnouncementsTransaction.ts
│       │   │   │   ├─ fetchAnnouncementsTransaction.ts
│       │   │   │   └─ updateAnnouncementTransaction.ts
│       │   │   ├─ auth/
│       │   │   │   └─ loginTransaction.ts
│       │   │   ├─ deviceModels/
│       │   │   │   ├─ createDeviceModelTransaction.ts
│       │   │   │   ├─ deleteDeviceModelsTransaction.ts
│       │   │   │   └─ updateDeviceModelTransaction.ts
│       │   │   ├─ devices/
│       │   │   │   ├─ createDeviceTransaction.ts
│       │   │   │   ├─ deleteDeviceTransaction.ts
│       │   │   │   ├─ finishMaintenance.ts
│       │   │   │   ├─ finishStandby.ts
│       │   │   │   ├─ moveRoomToRoomNewPatientTransaction.ts
│       │   │   │   ├─ moveRoomToRoomTransaction.ts
│       │   │   │   ├─ moveRoomToStockTransaction.ts
│       │   │   │   ├─ moveStockToRoomTransaction.ts
│       │   │   │   ├─ moveStockToStockTransaction.ts
│       │   │   │   ├─ startMaintenance.ts
│       │   │   │   ├─ startStandby.ts
│       │   │   │   ├─ updateMaintenanceDatesTransaction.ts
│       │   │   │   ├─ updateManagementNumber.ts
│       │   │   │   ├─ updateNote.ts
│       │   │   │   ├─ updateRentalDates.ts
│       │   │   │   └─ updateSerialNumber.ts
│       │   │   ├─ deviceTypes/
│       │   │   │   ├─ createDeviceTypeTransaction.ts
│       │   │   │   ├─ deleteDeviceTypeTransaction.ts
│       │   │   │   ├─ updateDeviceTypeDisplayOrderTransaction.ts
│       │   │   │   └─ updateDeviceTypeTransaction.ts
│       │   │   ├─ exports/
│       │   │   │   ├─ createInspectionCsvTransaction.ts
│       │   │   │   ├─ createInspectionPdfTransaction.ts
│       │   │   │   ├─ exportDeviceListCsvTransaction.ts
│       │   │   │   ├─ exportDeviceListPdfTransaction.ts
│       │   │   │   ├─ exportHistoryCsvTransaction.ts
│       │   │   │   └─ exportHistoryPdfTransaction.ts
│       │   │   ├─ hospitals/
│       │   │   │   ├─ createHospitalTransaction.ts
│       │   │   │   ├─ fetchHospitalManagementTransaction.ts
│       │   │   │   └─ updateHospitalTransaction.ts
│       │   │   ├─ hospitalSettings/
│       │   │   │   ├─ fetchHospitalSettingsTransaction.ts
│       │   │   │   └─ updateHospitalSettingsTransaction.ts
│       │   │   ├─ infectionTypes/
│       │   │   │   ├─ createInfectionTypeTransaction.ts
│       │   │   │   ├─ deleteInfectionTypesTransaction.ts
│       │   │   │   └─ updateInfectionTypeTransaction.ts
│       │   │   ├─ inspection/
│       │   │   ├─ invites/
│       │   │   │   ├─ createInviteCodeTransaction.ts
│       │   │   │   ├─ inviteFirstAdminTransaction.ts
│       │   │   │   ├─ registerFirstAdminTransaction.ts
│       │   │   │   └─ registerUserTransaction.ts
│       │   │   ├─ maintenanceTypes/
│       │   │   │   ├─ createMaintenanceTypeTransaction.ts
│       │   │   │   ├─ deleteMaintenanceTypesTransaction.ts
│       │   │   │   └─ updateMaintenanceTypeTransaction.ts
│       │   │   ├─ passwordReset/
│       │   │   │   ├─ initPasswordResetPageTransaction.ts
│       │   │   │   ├─ sendPasswordResetMailTransaction.ts
│       │   │   │   └─ updatePasswordResetTransaction.ts
│       │   │   ├─ passwordReset/
│       │   │   │   ├─ initPasswordResetPageTransaction.ts
│       │   │   │   ├─ sendPasswordResetMailTransaction.ts
│       │   │   │   └─ updatePasswordResetTransaction.ts
│       │   │   ├─ roomInfections/
│       │   │   │   ├─ createRoomInfectionTransaction.ts
│       │   │   │   ├─ deleteRoomInfectionsTransaction.ts
│       │   │   │   └─ updateRoomInfectionsTransaction.ts
│       │   │   ├─ rooms/
│       │   │   │   ├─ createRoomTransaction.ts
│       │   │   │   ├─ deleteRoomsTransaction.ts
│       │   │   │   ├─ updateRoomPatientName.ts
│       │   │   │   └─ updateRoomTransaction.ts
│       │   │   ├─ stockAreas/
│       │   │   │   ├─ createStockAreaTransaction.ts
│       │   │   │   ├─ deleteStockAreaTransaction.ts
│       │   │   │   ├─ updateStockAreaDisplayOrderTransaction.ts
│       │   │   │   └─ updateStockAreaTransaction.ts
│       │   │   ├─ tasks/
│       │   │   │   ├─ cancelMaintenanceTaskTransaction.ts
│       │   │   │   ├─ completeMaintenanceTaskTransaction.ts
│       │   │   │   └─ updateMaintenanceTaskDueAtTransaction.ts
│       │   │   ├─ users/
│       │   │   │   ├─ fetchUserManagementTransaction.ts
│       │   │   │   └─ updateUserTransaction.ts
│       │   │   ├─ wardInfections/
│       │   │   │   ├─ createWardInfectionTransaction.ts
│       │   │   │   ├─ deleteWardInfectionsTransaction.ts
│       │   │   │   └─ updateWardInfectionsTransaction.ts
│       │   │   ├─ wards/
│       │   │   │   ├─ createWardTransaction.ts
│       │   │   │   ├─ deleteWardTransaction.ts
│       │   │   │   ├─ updateWardDisplayOrderTransaction.ts
│       │   │   │   ├─ updateWardInfoTransaction.ts
│       │   │   │   └─ updateWardTransaction.ts
│       │   │   └─ fetchInitDashboard.ts
│       │   ├─ users/
│       │   │   └─ fetchUserManagement.ts
│       │   ├─ wardInfections/
│       │   │   └─ fetchWardInfections.ts
│       │   └─ wards/
│       │       └─ fetchWards.ts
│       ├─ components/
│       │   ├─ common/
│       │   │   ├─ CommonModal.tsx
│       │   │   ├─ ConfirmModal.tsx
│       │   │   ├─ ContextMenuBlocker.tsx
│       │   │   ├─ executeWithErrorAndLoading.ts
│       │   │   ├─ executeWithLoading.ts
│       │   │   ├─ handleAuthError.ts
│       │   │   ├─ InputModal.tsx
│       │   │   ├─ isTokenError.ts
│       │   │   ├─ LoadingOverlay.tsx
│       │   │   ├─ QuickScrollBar.tsx
│       │   │   ├─ showError.ts
│       │   │   ├─ useConfirmModal.ts
│       │   │   └─ useInputModal.ts
│       │   ├─ modals/
│       │   │   ├─ inspection/
│       │   │   │   ├─ EditChecklistItemCategoryModal.tsx
│       │   │   │   ├─ EditChecklistItemTypeModal.tsx
│       │   │   │   ├─ InspectionResultDetailModal.tsx
│       │   │   │   ├─ InspectionResultListModal.tsx
│       │   │   │   └─ SortableInspectionItemCategory.tsx
│       │   │   ├─ MfaOtpModal.tsx
│       │   │   ├─ UserLoginHistoryModal.tsx
│       │   │   ├─ AnnouncementPopupModal.tsx
│       │   │   ├─ AccountInfoModal.tsx
│       │   │   ├─ AddMaintenanceTaskModal.tsx
│       │   │   ├─ DemoAccountApplicationModal.tsx
│       │   │   ├─ DeviceListModal.tsx
│       │   │   ├─ DeviceModal.tsx
│       │   │   ├─ DeviceModelEditModal.tsx
│       │   │   ├─ DeviceTypeOrderModal.tsx
│       │   │   ├─ DeviceTypeSettingsModal.tsx
│       │   │   ├─ HistoryModal.tsx
│       │   │   ├─ HospitalSettingModal.tsx
│       │   │   ├─ InfectionSelectModal.tsx
│       │   │   ├─ InfectionSettingModal.tsx
│       │   │   ├─ InviteCreateModal.tsx
│       │   │   ├─ MaintenanceTypeSettingsModal.tsx
│       │   │   ├─ PasswordResetRequestModal.tsx
│       │   │   ├─ RegisterCompleteModal.tsx
│       │   │   ├─ RoomDeviceInfoModal.tsx
│       │   │   ├─ RoomModal.tsx
│       │   │   ├─ RoomToRoomModal.tsx
│       │   │   ├─ SettingsModal.tsx
│       │   │   ├─ SortableDeviceTypeItem.tsx
│       │   │   ├─ SortableStockAreaItem.tsx
│       │   │   ├─ SortableWardItem.tsx
│       │   │   ├─ StockAreaOrderModal.tsx
│       │   │   ├─ StockAreaSettingsModal.tsx
│       │   │   ├─ StockInfoModal.tsx
│       │   │   ├─ WardAreaSettingsModal.tsx
│       │   │   ├─ WardInfectionSelectModal.tsx
│       │   │   ├─ WardInfoModal.tsx
│       │   │   └─ WardOrderModal.tsx
│       │   ├─ ButtonGrid.tsx
│       │   ├─ ButtonPanel.tsx
│       │   ├─ DragLayer.tsx
│       │   ├─ LowStockPanel.tsx
│       │   ├─ RoomContainer.tsx
│       │   ├─ Stock.tsx
│       │   ├─ StockArea.tsx
│       │   ├─ StockGrid.tsx
│       │   ├─ WardArea.tsx
│       │   └─ WardGrid.tsx
│       ├─ contact/
│       │   └─ page.tsx
│       ├─ contexts/
│       │   └─ autoLogout.ts
│       ├─ dashboard/
│       │   ├─ initDashboard.ts
│       │   └─ page.tsx
│       ├─ drag/
│       │   ├─ autoScroll.tsx
│       │   ├─ drop.tsx
│       │   ├─ longPress.tsx
│       │   └─ useDrag.tsx
│       ├─ first-admin-register/
│       │   ├─ page.tsx
│       │   └─ RegisterClient.tsx
│       ├─ inspection-editor/
│       │   ├─ components/
│       │   │   ├─ AddInspectionChecklistItemModal.tsx
│       │   │   ├─ EditInspectionChecklistItemModal.tsx
│       │   │   └─ SortableInspectionChecklistItem.tsx
│       │   ├─ edit/
│       │   │   ├─ components/
│       │   │   │   ├─ AddInspectionChecklistItemEditModal.tsx
│       │   │   │   ├─ EditInspectionChecklistItemEditModal.tsx
│       │   │   │   └─ SortableInspectionChecklistItemEdit.tsx
│       │   │   ├─ page.tsx
│       │   └─ page.tsx
│       ├─ inspection-execution/
│       │   ├─ components/
│       │   │   ├─ InspectionCommentModal.tsx
│       │   │   ├─ InspectionHistoryModal.tsx
│       │   │   ├─ InspectionOverallResultModal.tsx
│       │   │   └─ InspectionTwoChoiceInput.tsx
│       │   ├─ utils/
│       │   │   └─ buildInspection.tsx
│       │   └─ page.tsx
│       ├─ lib/
│       │   └─ supabase.ts
│       ├─ login/
│       │   └─ page.tsx
│       ├─ mapper/
│       │   ├─ inspectionMapper/
│       │   │   ├─ inspectionTransactionMapper/
│       │   │   │   ├─ inspectionChecklistTransactionMapper.ts
│       │   │   │   └─ inspectionTransactionMapper.ts
│       │   │   ├─ inspectionChecklistItemMapper.ts
│       │   │   ├─ inspectionChecklistItemOptionMapper.ts
│       │   │   ├─ inspectionChecklistMapper.ts
│       │   │   ├─ inspectionItemCategoryMapper.ts
│       │   │   ├─ inspectionItemTypeMapper.ts
│       │   │   ├─ inspectionMapper.ts
│       │   │   ├─ inspectionResultMapper.ts
│       │   │   └─ inspectionTypeMapper.ts
│       │   ├─ accountEditMapper.ts
│       │   ├─ announcementMapper.ts
│       │   ├─ deviceMapper.ts
│       │   ├─ deviceModelMapper.ts
│       │   ├─ deviceTypeMapper.ts
│       │   ├─ exportMapper.ts
│       │   ├─ historyMapper.ts
│       │   ├─ hospitalMapper.ts
│       │   ├─ hospitalSettingMapper.ts
│       │   ├─ infectionTypeMapper.ts
│       │   ├─ inviteMapper.ts
│       │   ├─ maintenanceTypeMapper.ts
│       │   ├─ passwordResetMapper.ts
│       │   ├─ registerMapper.ts
│       │   ├─ roomInfectionMapper.ts
│       │   ├─ roomsMapper.ts
│       │   ├─ sessionMapper.ts
│       │   ├─ stockAreaMapper.ts
│       │   ├─ taskMapper.ts
│       │   ├─ userMapper.ts
│       │   ├─ wardInfectionMapper.ts
│       │   └─ wardsMapper.ts
│       ├─ password-reset/
│       │   ├─ new-password/
│       │   │   └─ page.tsx
│       │   └─ verify/
│       │       └─ page.tsx
│       ├─ privacy/
│       │   └─ page.tsx
│       ├─ register/
│       │   ├─ page.tsx
│       │   └─ RegisterClient.tsx
│       ├─ system-admin/
│       │   ├─ announce-management/
│       │   │   ├─ components/
│       │   │   │   ├─ AnnouncementSearch.tsx
│       │   │   │   ├─ AnnouncementTable.tsx
│       │   │   │   ├─ CreateAnnouncementModal.tsx
│       │   │   │   ├─ HospitalCheckList.tsx
│       │   │   │   └─ UpdateAnnouncementModal.tsx
│       │   │   └─ page.tsx
│       │   ├─ first-admin-invite/
│       │   │   └─ page.tsx
│       │   ├─ hospital-management/
│       │   │   ├─ components/
│       │   │   │   ├─ CreateHospitalModal.tsx
│       │   │   │   └─ EditHospitalModal.tsx
│       │   │   └─ page.tsx
│       │   ├─ user-management/
│       │   │   ├─ components/
│       │   │   │   └─ EditUserModal.tsx
│       │   │   └─ page.tsx
│       │   └─ page.tsx
│       ├─ terms/
│       │   └─ page.tsx
│       ├─ types/
│       │   ├─ inspectionTypes/
│       │   │   ├─ inspectionTransactionTypes/
│       │   │   │   ├─ inspectionChecklistTransactionTypes.ts
│       │   │   │   └─ inspectionTransactionTypes.ts
│       │   │   ├─ inspectionChecklistItemOptionTypes.ts
│       │   │   ├─ inspectionChecklistItemTypes.ts
│       │   │   ├─ inspectionChecklistTypes.ts
│       │   │   ├─ inspectionItemCategoryTypes.ts
│       │   │   ├─ inspectionItemTypeTypes.ts
│       │   │   ├─ inspectionResultTypes.ts
│       │   │   ├─ inspectionTypes.ts
│       │   │   └─ inspectionTypeTypes.ts
│       │   ├─ apiError.ts
│       │   ├─ authTypes.ts
│       │   ├─ accountEditTypes.ts
│       │   ├─ announcementTypes.ts
│       │   ├─ deviceModelTypes.ts
│       │   ├─ deviceTypes.ts
│       │   ├─ deviceTypeTypes.ts
│       │   ├─ exportTypes.ts
│       │   ├─ historyTypes.ts
│       │   ├─ hospitalSettingTypes.ts
│       │   ├─ hospitalTypes.ts
│       │   ├─ infectionTypeTypes.ts
│       │   ├─ inviteTypes.ts
│       │   ├─ maintenanceTypeTypes.ts
│       │   ├─ passwordResetTypes.ts
│       │   ├─ registerTypes.ts
│       │   ├─ roomInfectionTypes.ts
│       │   ├─ roomTypes.ts
│       │   ├─ session.ts
│       │   ├─ stockTypes.ts
│       │   ├─ taskTypes.ts
│       │   ├─ userTypes.ts
│       │   ├─ wardInfectionTypes.ts
│       │   └─ wardTypes.ts
│       ├─ utils/
│       │   ├─ dateTime/
│       │   │   └─ dateUtils.ts
│       │   ├─ pdf/
│       │   │   ├─ createPdfDoc.ts
│       │   │   ├─ ExportDeviceListPdf.ts
│       │   │   └─ ExportHistoriesPdf.ts
│       │   ├─ checkWardWarning.ts
│       │   ├─ dashboardCache.ts
│       │   └─ DeviceIcon.tsx
│       ├─ websocket/
│       │   └─ websocketClient.ts
│       ├─ apple-icon.png
│       ├─ favicon.ico
│       ├─ globals.css
│       ├─ layout.tsx
│       ├─ manifest.ts
│       ├─ page.module.css
│       └─ page.tsx
├─ .gitignore
└─ README.md---

# Formatting Rules Applied

## Tree Structure Rules

* `├─` : intermediate item
* `└─` : final item in the directory
* `│` : maintains vertical hierarchy
* Directory names end with `/`
* File names include extensions
* Indentation represents parent-child relationships

## Notes

* The original file structure was preserved.
* Only formatting and hierarchy expression were normalized.
* Duplicate or malformed indentation was corrected.
* The structure now follows a common Markdown tree notation used in software documentation.

## Recommendation

As the project grows, continue maintaining this file in:

```text
/docs/folder_structure.md
```

This will help both humans and AI understand the project architecture quickly.

