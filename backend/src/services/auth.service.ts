//gets called through controllers to handle actual logic
import bcrypt from "bcrypt";
import jwt from "jsonwebtoken";
import { prisma } from "../lib/prisma";
import { generateToken } from "../utils/jwt";


export const userSignup = async(name: string, email: string, password: string, dob: string)=>{
    const hashedPassword = await bcrypt.hash(password, 10);

    const existingUser = await prisma.user.findUnique({
        where: {email},
    });
    if(existingUser){
        throw new Error("Email already registered");
    }

    const birthDate  = new Date(dob)
    //in case multiple users are being created by same mail
    try{
        const user = await prisma.user.create({
        data:{
            name,
            email,
            password: hashedPassword,
            birthDate: birthDate,
        },
    });

    //service sends entire object, controller decides cleaning which info to be sent.
    return user;
}catch(err: any){
        if(err.code === "P2002"){
            throw new Error("Email already exists");
        }
        throw err;
    }
};

export const userLogin = async(email: string, password: string)=>{
    const user = await prisma.user.findUnique({
        where: {email}
    });

    if(!user) throw new Error("User not found");

    const matches = await bcrypt.compare(password, user.password);
    if(!matches) throw new Error("Invalid Credentials");

    //if there is no secret then token won't form
    if (!process.env.JWT_SECRET) {
    throw new Error("JWT secret not defined");
    }

    const token = generateToken(user.userId);

    return {user, token};
}