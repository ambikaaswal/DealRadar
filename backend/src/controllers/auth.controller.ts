//refers to services and returns controlled user info from services to routes.
import {Request, Response} from "express";
import {userLogin, userSignup} from "../services/auth.service";

export const signup = async(req:Request, res:Response)=>{
    try{
        const {name, email, password, dob} = req.body;

        const user = await userSignup(name, email, password, dob);

        //controller sends refined data not service:
        res.status(201).json({
            userId: user.userId,
            email: user.email,
            name: user.name
        });
    }catch(err: any){
        res.status(400).json({error: err.message});
    }
};

export const login = async(req:Request, res:Response)=>{
    try{
        const {email, password}  = req.body;
        const data = await userLogin(email, password);
        res.json({name:data.user.name,
            email:data.user.email, 
            userId:data.user.userId, 
            token: data.token})  
    }catch(err:any){
        res.status(400).json({error:err.message});
    }
}