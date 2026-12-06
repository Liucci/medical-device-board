import { login } from "../../auth/login"
import { LoginFrontType } from "../../../types/authTypes"


export const loginTransactionMfa = async (data: LoginFrontType) => {
    console.log("loginTransactionMfa")

    await login(data)
}