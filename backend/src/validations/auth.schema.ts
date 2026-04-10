import {z} from "zod";

export const signupSchema = z.object({
    name: z.string().min(2,"Name too short"),
    email: z.string().email({message: "Invalid email"}),
    password: z.string().min(6, "Password must be at least 6 chars"),
    // dob: z.string()
    dob: z.string().refine((val) => !isNaN(Date.parse(val)), {
    message: "Invalid date format"
})
})

export const loginSchema = z.object({
  email: z.string().email(),
  password: z.string().min(6)
});