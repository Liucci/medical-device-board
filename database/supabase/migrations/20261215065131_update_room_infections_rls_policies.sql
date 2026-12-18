
-- Update RLS policies for room_infections
-- Allow all roles except viewer to perform CRUD operations.
-- Keep hospital-level data isolation.

-- INSERT
DROP POLICY IF EXISTS room_infections_insert
ON public.room_infections;

CREATE POLICY room_infections_insert
ON public.room_infections
FOR INSERT
TO public
WITH CHECK (
    hospital_id = (
        SELECT users.hospital_id
        FROM public.users
        WHERE users.id = auth.uid()
    )
    AND EXISTS (
        SELECT 1
        FROM public.users
        WHERE users.id = auth.uid()
        AND users.role <> 'viewer'
    )
);

-- UPDATE
DROP POLICY IF EXISTS room_infections_update
ON public.room_infections;

CREATE POLICY room_infections_update
ON public.room_infections
FOR UPDATE
TO public
USING (
    hospital_id = (
        SELECT users.hospital_id
        FROM public.users
        WHERE users.id = auth.uid()
    )
    AND EXISTS (
        SELECT 1
        FROM public.users
        WHERE users.id = auth.uid()
        AND users.role <> 'viewer'
    )
)
WITH CHECK (
    hospital_id = (
        SELECT users.hospital_id
        FROM public.users
        WHERE users.id = auth.uid()
    )
);

-- DELETE
DROP POLICY IF EXISTS room_infections_delete
ON public.room_infections;

CREATE POLICY room_infections_delete
ON public.room_infections
FOR DELETE
TO public
USING (
    hospital_id = (
        SELECT users.hospital_id
        FROM public.users
        WHERE users.id = auth.uid()
    )
    AND EXISTS (
        SELECT 1
        FROM public.users
        WHERE users.id = auth.uid()
        AND users.role <> 'viewer'
    )
);
