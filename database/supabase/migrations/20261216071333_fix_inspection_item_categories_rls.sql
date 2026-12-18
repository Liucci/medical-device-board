-- inspection_item_categories SELECT policy
-- Allow authenticated users in the same hospital and shared categories.

DROP POLICY IF EXISTS inspection_item_categories_select
ON public.inspection_item_categories;

CREATE POLICY inspection_item_categories_select
ON public.inspection_item_categories
FOR SELECT
TO authenticated
USING (
    EXISTS (
        SELECT 1
        FROM public.users
        WHERE users.id = auth.uid()
          AND users.hospital_id = inspection_item_categories.hospital_id
    )
    OR inspection_item_categories.hospital_id IS NULL
);


-- inspection_item_categories DELETE policy
-- Restrict the policy role from public to authenticated.

DROP POLICY IF EXISTS inspection_item_categories_delete
ON public.inspection_item_categories;

CREATE POLICY inspection_item_categories_delete
ON public.inspection_item_categories
FOR DELETE
TO authenticated
USING (
    hospital_id = (
        SELECT users.hospital_id
        FROM public.users
        WHERE users.id = auth.uid()
    )
);