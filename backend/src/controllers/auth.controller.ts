//refers to services and returns controlled user info from services to routes.
import {Request, Response} from "express";
import {userLogin, userSignup} from "../services/auth.service";
import { signupSchema, loginSchema } from "../validations/auth.schema";

export const signup = async(req:Request, res:Response)=>{
    try{
        const result = signupSchema.safeParse(req.body);
        if(!result.success){
            return res.status(400).json({
                success: false,
                error: result.error.issues[0].message
            });
        }
        const {name, email, password, dob} = result.data;

        const user = await userSignup(name, email, password, dob);

        //controller sends refined data not service:
        res.status(201).json({
            success: true,
            data:{userId: user.userId,
            email: user.email,
            name: user.name}
        });
    }catch(err: any){
        return res.status(400).json({
            success: false,
            error: err.message
        });
    }
};

export const login = async(req:Request, res:Response)=>{
    try{
        const result = loginSchema.safeParse(req.body);

        if(!result.success){
            return res.status(400).json({
                success: false,
                error: result.error.issues[0].message
            });
        }

        const {email, password}  = result.data;

        const data = await userLogin(email, password);
        res.json({
            success: true,
             data: {
            name:data.user.name,
            email:data.user.email, 
            userId:data.user.userId, 
            token: data.token}
        })  
    }catch(err:any){
        return res.status(400).json({
            success: false,
            error:err.message});
    }
}