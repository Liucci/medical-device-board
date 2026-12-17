import { AreaLastUpdatedType, AreaLastUpdatedDBType } from "../types/areaLastUpdatedTypes"
// DB → UI
export const normalizeAreaLastUpdated = (d: AreaLastUpdatedDBType): AreaLastUpdatedType => ({
                                                                                              stockUpdatedAt: d.stock_updated_at,
                                                                                              wardUpdatedAt: d.ward_updated_at
                                                                                            })