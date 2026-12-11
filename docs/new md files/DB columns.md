| table_name                        | ordinal_position | column_name                | data_type                   | pk  | fk                            | is_nullable |
| --------------------------------- | ---------------- | -------------------------- | --------------------------- | --- | ----------------------------- | ----------- |
| account_edit_codes                | 1                | id                         | bigint                      | YES |                               | NO          |
| account_edit_codes                | 2                | user_id                    | uuid                        |     | users.id                      | NO          |
| account_edit_codes                | 3                | code                       | text                        |     |                               | NO          |
| account_edit_codes                | 4                | used                       | boolean                     |     |                               | NO          |
| account_edit_codes                | 5                | expires_at                 | timestamp with time zone    |     |                               | NO          |
| account_edit_codes                | 6                | created_at                 | timestamp with time zone    |     |                               | NO          |
| announcement_hospitals            | 1                | announcement_id            | bigint                      | YES | announcements.id              | NO          |
| announcement_hospitals            | 2                | hospital_id                | uuid                        | YES | hospitals.id                  | NO          |
| announcements                     | 1                | id                         | bigint                      | YES |                               | NO          |
| announcements                     | 2                | message                    | text                        |     |                               | NO          |
| announcements                     | 3                | start_at                   | timestamp with time zone    |     |                               | NO          |
| announcements                     | 4                | end_at                     | timestamp with time zone    |     |                               | NO          |
| announcements                     | 5                | is_active                  | boolean                     |     |                               | NO          |
| announcements                     | 6                | updated_at                 | timestamp with time zone    |     |                               | NO          |
| announcements                     | 7                | created_at                 | timestamp with time zone    |     |                               | NO          |
| device_histories                  | 1                | id                         | bigint                      | YES |                               | NO          |
| device_histories                  | 2                | device_id                  | bigint                      |     |                               | NO          |
| device_histories                  | 3                | action_type                | text                        |     |                               | NO          |
| device_histories                  | 4                | management_number          | text                        |     |                               | YES         |
| device_histories                  | 5                | serial_number              | text                        |     |                               | YES         |
| device_histories                  | 6                | note                       | text                        |     |                               | YES         |
| device_histories                  | 7                | message                    | text                        |     |                               | YES         |
| device_histories                  | 8                | created_at                 | timestamp with time zone    |     |                               | NO          |
| device_histories                  | 9                | patient_name               | text                        |     |                               | YES         |
| device_histories                  | 10               | device_type_name           | text                        |     |                               | YES         |
| device_histories                  | 11               | device_model_name          | text                        |     |                               | YES         |
| device_histories                  | 12               | room_name                  | text                        |     |                               | YES         |
| device_histories                  | 13               | stock_area_name            | text                        |     |                               | YES         |
| device_histories                  | 14               | maintenance_started_at     | date                        |     |                               | YES         |
| device_histories                  | 15               | maintenance_finished_at    | date                        |     |                               | YES         |
| device_histories                  | 16               | standby_started_at         | date                        |     |                               | YES         |
| device_histories                  | 17               | standby_finished_at        | date                        |     |                               | YES         |
| device_histories                  | 18               | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| device_histories                  | 19               | action_by                  | uuid                        |     | users.id                      | YES         |
| device_histories                  | 20               | action_by_name             | text                        |     |                               | YES         |
| device_maintenance_logs           | 1                | id                         | bigint                      | YES |                               | NO          |
| device_maintenance_logs           | 2                | device_id                  | bigint                      |     | devices.id                    | NO          |
| device_maintenance_logs           | 3                | maintenance_type_id        | bigint                      |     | maintenance_types.id          | NO          |
| device_maintenance_logs           | 4                | performed_at               | timestamp with time zone    |     |                               | NO          |
| device_maintenance_logs           | 5                | task_id                    | bigint                      |     | device_maintenance_tasks.id   | YES         |
| device_maintenance_logs           | 6                | note                       | text                        |     |                               | YES         |
| device_maintenance_logs           | 7                | created_at                 | timestamp with time zone    |     |                               | YES         |
| device_maintenance_logs           | 8                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| device_maintenance_tasks          | 1                | id                         | bigint                      | YES |                               | NO          |
| device_maintenance_tasks          | 2                | device_id                  | bigint                      |     | devices.id                    | NO          |
| device_maintenance_tasks          | 3                | maintenance_type_id        | bigint                      |     | maintenance_types.id          | NO          |
| device_maintenance_tasks          | 4                | due_at                     | timestamp with time zone    |     |                               | NO          |
| device_maintenance_tasks          | 5                | completed_at               | timestamp with time zone    |     |                               | YES         |
| device_maintenance_tasks          | 6                | created_at                 | timestamp with time zone    |     |                               | YES         |
| device_maintenance_tasks          | 7                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| device_maintenance_tasks          | 8                | completed_by               | uuid                        |     | users.id                      | YES         |
| device_maintenance_tasks          | 9                | is_active                  | boolean                     |     |                               | NO          |
| device_models                     | 1                | id                         | integer                     | YES |                               | NO          |
| device_models                     | 2                | device_type_id             | integer                     |     | device_types.id               | YES         |
| device_models                     | 3                | name                       | text                        |     |                               | NO          |
| device_models                     | 4                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| device_models                     | 5                | display_remaining_count    | boolean                     |     |                               | NO          |
| device_models                     | 6                | remaining_alert_count      | integer                     |     |                               | NO          |
| device_types                      | 1                | id                         | integer                     | YES |                               | NO          |
| device_types                      | 2                | name                       | text                        |     |                               | NO          |
| device_types                      | 3                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| device_types                      | 4                | icon_color                 | text                        |     |                               | NO          |
| device_types                      | 5                | display_order              | integer                     |     |                               | NO          |
| devices                           | 1                | id                         | integer                     | YES |                               | NO          |
| devices                           | 2                | type                       | integer                     |     |                               | YES         |
| devices                           | 3                | model                      | integer                     |     |                               | YES         |
| devices                           | 4                | asset_type                 | text                        |     |                               | YES         |
| devices                           | 5                | status                     | text                        |     |                               | NO          |
| devices                           | 6                | stock_area_id              | integer                     |     | stock_areas.id                | YES         |
| devices                           | 7                | room_id                    | integer                     |     | rooms.id                      | YES         |
| devices                           | 8                | management_number          | text                        |     |                               | YES         |
| devices                           | 9                | serial_number              | text                        |     |                               | YES         |
| devices                           | 10               | note                       | text                        |     |                               | YES         |
| devices                           | 11               | created_at                 | timestamp without time zone |     |                               | YES         |
| devices                           | 12               | rental_start_date          | date                        |     |                               | YES         |
| devices                           | 13               | rental_end_date            | date                        |     |                               | YES         |
| devices                           | 14               | is_under_maintenance       | boolean                     |     |                               | NO          |
| devices                           | 15               | maintenance_started_at     | date                        |     |                               | YES         |
| devices                           | 16               | maintenance_finished_at    | date                        |     |                               | YES         |
| devices                           | 17               | standby                    | boolean                     |     |                               | NO          |
| devices                           | 18               | standby_started_at         | date                        |     |                               | YES         |
| devices                           | 19               | standby_finished_at        | date                        |     |                               | YES         |
| devices                           | 20               | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| devices                           | 21               | created_by                 | uuid                        |     | users.id                      | YES         |
| devices                           | 22               | updated_by                 | uuid                        |     | users.id                      | YES         |
| devices                           | 23               | updated_at                 | timestamp with time zone    |     |                               | YES         |
| hospital_settings                 | 1                | hospital_id                | uuid                        | YES | hospitals.id                  | NO          |
| hospital_settings                 | 2                | show_patient_name          | boolean                     |     |                               | NO          |
| hospital_settings                 | 3                | auto_logout_enabled        | boolean                     |     |                               | NO          |
| hospital_settings                 | 4                | auto_logout_time           | time without time zone      |     |                               | YES         |
| hospital_settings                 | 5                | created_at                 | timestamp with time zone    |     |                               | NO          |
| hospital_settings                 | 6                | updated_at                 | timestamp with time zone    |     |                               | NO          |
| hospital_settings                 | 7                | clear_device_info_on_stock | boolean                     |     |                               | NO          |
| hospitals                         | 1                | id                         | uuid                        | YES |                               | NO          |
| hospitals                         | 2                | hospital_name              | text                        |     |                               | NO          |
| hospitals                         | 3                | created_at                 | timestamp with time zone    |     |                               | NO          |
| hospitals                         | 4                | is_active                  | boolean                     |     |                               | NO          |
| hospitals                         | 5                | updated_at                 | timestamp with time zone    |     |                               | YES         |
| hospitals                         | 6                | price_plan                 | text                        |     |                               | YES         |
| hospitals                         | 7                | note                       | text                        |     |                               | YES         |
| infection_types                   | 1                | id                         | bigint                      | YES |                               | NO          |
| infection_types                   | 2                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| infection_types                   | 3                | name                       | text                        |     |                               | NO          |
| infection_types                   | 4                | color                      | text                        |     |                               | NO          |
| inspection_checklist_item_options | 1                | id                         | bigint                      | YES |                               | NO          |
| inspection_checklist_item_options | 2                | checklist_item_id          | bigint                      |     | inspection_checklist_items.id | NO          |
| inspection_checklist_item_options | 3                | value                      | text                        |     |                               | NO          |
| inspection_checklist_item_options | 4                | display_order              | integer                     |     |                               | NO          |
| inspection_checklist_items        | 1                | id                         | integer                     | YES |                               | NO          |
| inspection_checklist_items        | 2                | checklist_id               | integer                     |     | inspection_checklists.id      | NO          |
| inspection_checklist_items        | 3                | display_order              | integer                     |     |                               | NO          |
| inspection_checklist_items        | 4                | item_name                  | text                        |     |                               | NO          |
| inspection_checklist_items        | 5                | item_type_id               | integer                     |     | inspection_item_types.id      | NO          |
| inspection_checklist_items        | 6                | required                   | boolean                     |     |                               | NO          |
| inspection_checklist_items        | 7                | default_value              | text                        |     |                               | YES         |
| inspection_checklist_items        | 8                | options                    | jsonb                       |     |                               | YES         |
| inspection_checklist_items        | 9                | unit                       | text                        |     |                               | YES         |
| inspection_checklist_items        | 10               | category_id                | bigint                      |     | inspection_item_categories.id | YES         |
| inspection_checklists             | 1                | id                         | integer                     | YES |                               | NO          |
| inspection_checklists             | 2                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| inspection_checklists             | 3                | inspection_type_id         | integer                     |     | inspection_types.id           | NO          |
| inspection_checklists             | 4                | device_type_id             | integer                     |     | device_types.id               | NO          |
| inspection_checklists             | 5                | device_model_id            | integer                     |     | device_models.id              | YES         |
| inspection_checklists             | 6                | name                       | text                        |     |                               | NO          |
| inspection_checklists             | 7                | version                    | integer                     |     |                               | NO          |
| inspection_checklists             | 8                | is_active                  | boolean                     |     |                               | NO          |
| inspection_checklists             | 9                | created_at                 | timestamp with time zone    |     |                               | NO          |
| inspection_checklists             | 10               | updated_at                 | timestamp with time zone    |     |                               | NO          |
| inspection_item_categories        | 1                | id                         | bigint                      | YES |                               | NO          |
| inspection_item_categories        | 2                | hospital_id                | uuid                        |     | hospitals.id                  | YES         |
| inspection_item_categories        | 3                | name                       | text                        |     |                               | NO          |
| inspection_item_categories        | 4                | display_order              | integer                     |     |                               | NO          |
| inspection_item_categories        | 5                | is_active                  | boolean                     |     |                               | NO          |
| inspection_item_categories        | 6                | exclude_when_standby       | boolean                     |     |                               | NO          |
| inspection_item_types             | 1                | id                         | integer                     | YES |                               | NO          |
| inspection_item_types             | 2                | name                       | text                        |     |                               | NO          |
| inspection_item_types             | 3                | description                | text                        |     |                               | YES         |
| inspection_item_types             | 4                | is_active                  | boolean                     |     |                               | NO          |
| inspection_item_types             | 5                | input_type                 | text                        |     |                               | NO          |
| inspection_item_types             | 6                | options                    | jsonb                       |     |                               | YES         |
| inspection_item_types             | 7                | is_custom_option           | boolean                     |     |                               | NO          |
| inspection_results                | 1                | id                         | bigint                      | YES |                               | NO          |
| inspection_results                | 2                | inspection_id              | bigint                      |     | inspections.id                | NO          |
| inspection_results                | 3                | value                      | text                        |     |                               | YES         |
| inspection_results                | 4                | category_name              | text                        |     |                               | NO          |
| inspection_results                | 5                | category_display_order     | integer                     |     |                               | NO          |
| inspection_results                | 6                | item_name                  | text                        |     |                               | YES         |
| inspection_results                | 7                | item_display_order         | integer                     |     |                               | YES         |
| inspection_results                | 8                | unit                       | text                        |     |                               | YES         |
| inspection_types                  | 1                | id                         | integer                     | YES |                               | NO          |
| inspection_types                  | 2                | name                       | text                        |     |                               | NO          |
| inspection_types                  | 3                | is_active                  | boolean                     |     |                               | NO          |
| inspection_types                  | 4                | hospital_id                | uuid                        |     | hospitals.id                  | YES         |
| inspections                       | 1                | id                         | bigint                      | YES |                               | NO          |
| inspections                       | 2                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| inspections                       | 3                | overall_result             | text                        |     |                               | YES         |
| inspections                       | 4                | comment                    | text                        |     |                               | YES         |
| inspections                       | 5                | created_at                 | timestamp with time zone    |     |                               | NO          |
| inspections                       | 6                | patient_name               | text                        |     |                               | YES         |
| inspections                       | 7                | device_type_name           | text                        |     |                               | YES         |
| inspections                       | 8                | device_model_name          | text                        |     |                               | YES         |
| inspections                       | 9                | management_number          | text                        |     |                               | YES         |
| inspections                       | 10               | serial_number              | text                        |     |                               | YES         |
| inspections                       | 11               | ward_name                  | text                        |     |                               | YES         |
| inspections                       | 12               | room_name                  | text                        |     |                               | YES         |
| inspections                       | 13               | performed_by_name          | text                        |     |                               | YES         |
| inspections                       | 14               | inspection_type_name       | text                        |     |                               | YES         |
| inspections                       | 15               | checklist_name             | text                        |     |                               | YES         |
| inspections                       | 16               | checklist_id               | bigint                      |     |                               | YES         |
| inspections                       | 17               | checklist_version          | integer                     |     |                               | YES         |
| inspections                       | 18               | device_id                  | integer                     |     |                               | NO          |
| invite_codes                      | 1                | code                       | text                        |     |                               | NO          |
| invite_codes                      | 2                | hospital_id                | uuid                        |     |                               | YES         |
| invite_codes                      | 3                | role                       | text                        |     |                               | NO          |
| invite_codes                      | 4                | created_by                 | uuid                        |     | users.id                      | YES         |
| invite_codes                      | 5                | used                       | boolean                     |     |                               | YES         |
| invite_codes                      | 6                | expires_at                 | timestamp with time zone    |     |                               | YES         |
| invite_codes                      | 7                | created_at                 | timestamp with time zone    |     |                               | YES         |
| invite_codes                      | 8                | email                      | text                        |     |                               | YES         |
| invite_codes                      | 9                | id                         | bigint                      | YES |                               | NO          |
| invite_codes                      | 10               | hospital_name              | text                        |     |                               | YES         |
| maintenance_types                 | 1                | id                         | bigint                      | YES |                               | NO          |
| maintenance_types                 | 2                | name                       | text                        |     |                               | NO          |
| maintenance_types                 | 3                | device_type_id             | bigint                      |     | device_types.id               | NO          |
| maintenance_types                 | 4                | device_model_id            | bigint                      |     | device_models.id              | YES         |
| maintenance_types                 | 5                | interval_days              | integer                     |     |                               | NO          |
| maintenance_types                 | 6                | warning_days               | integer                     |     |                               | YES         |
| maintenance_types                 | 7                | auto_create_on_drop        | boolean                     |     |                               | YES         |
| maintenance_types                 | 8                | is_active                  | boolean                     |     |                               | YES         |
| maintenance_types                 | 9                | created_at                 | timestamp with time zone    |     |                               | YES         |
| maintenance_types                 | 10               | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| maintenance_types                 | 11               | depend_device_status       | text                        |     |                               | NO          |
| otp_challenges                    | 1                | id                         | uuid                        | YES |                               | NO          |
| otp_challenges                    | 2                | user_id                    | uuid                        |     | users.id                      | NO          |
| otp_challenges                    | 3                | otp_hash                   | text                        |     |                               | NO          |
| otp_challenges                    | 4                | used                       | boolean                     |     |                               | NO          |
| otp_challenges                    | 5                | expires_at                 | timestamp with time zone    |     |                               | NO          |
| otp_challenges                    | 6                | created_at                 | timestamp with time zone    |     |                               | NO          |
| otp_challenges                    | 7                | resend_count               | integer                     |     |                               | NO          |
| password_reset_codes              | 1                | id                         | bigint                      | YES |                               | NO          |
| password_reset_codes              | 2                | code                       | text                        |     |                               | NO          |
| password_reset_codes              | 3                | email                      | text                        |     |                               | NO          |
| password_reset_codes              | 4                | used                       | boolean                     |     |                               | NO          |
| password_reset_codes              | 5                | expires_at                 | timestamp with time zone    |     |                               | NO          |
| password_reset_codes              | 6                | created_at                 | timestamp with time zone    |     |                               | NO          |
| room_infections                   | 1                | id                         | bigint                      | YES |                               | NO          |
| room_infections                   | 2                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| room_infections                   | 3                | room_id                    | bigint                      |     | rooms.id                      | NO          |
| room_infections                   | 4                | infection_type_id          | bigint                      |     | infection_types.id            | NO          |
| rooms                             | 1                | id                         | integer                     | YES |                               | NO          |
| rooms                             | 2                | ward_id                    | integer                     |     | wards.id                      | YES         |
| rooms                             | 3                | name                       | text                        |     |                               | NO          |
| rooms                             | 4                | patient_name               | text                        |     |                               | YES         |
| rooms                             | 5                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| stock_areas                       | 1                | id                         | integer                     | YES |                               | NO          |
| stock_areas                       | 2                | name                       | text                        |     |                               | NO          |
| stock_areas                       | 3                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| stock_areas                       | 4                | display_order              | integer                     |     |                               | NO          |
| users                             | 1                | id                         | uuid                        | YES |                               | NO          |
| users                             | 1                | id                         | uuid                        | YES |                               | NO          |
| users                             | 2                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| users                             | 3                | email                      | text                        |     |                               | NO          |
| users                             | 4                | display_name               | text                        |     |                               | NO          |
| users                             | 5                | role                       | text                        |     |                               | NO          |
| users                             | 6                | is_active                  | boolean                     |     |                               | NO          |
| users                             | 7                | created_at                 | timestamp with time zone    |     |                               | NO          |
| users                             | 8                | updated_at                 | timestamp with time zone    |     |                               | NO          |
| users                             | 9                | otp_try_count              | integer                     |     |                               | NO          |
| users                             | 10               | otp_lock_until             | timestamp with time zone    |     |                               | YES         |
| ward_infections                   | 1                | id                         | bigint                      | YES |                               | NO          |
| ward_infections                   | 2                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| ward_infections                   | 3                | ward_id                    | bigint                      |     | wards.id                      | NO          |
| ward_infections                   | 4                | infection_type_id          | bigint                      |     | infection_types.id            | NO          |
| wards                             | 1                | id                         | integer                     | YES |                               | NO          |
| wards                             | 2                | name                       | text                        |     |                               | NO          |
| wards                             | 3                | hospital_id                | uuid                        |     | hospitals.id                  | NO          |
| wards                             | 4                | display_order              | integer                     |     |                               | NO          |
| wards                             | 5                | status                     | text                        |     |                               | YES         |
| wards                             | 6                | note                       | text                        |     |                               | YES         |