import jwt from "jsonwebtoken";
const JWT_SECRET = process.env.JWT_SECRET!;

export const generateToken = (userId: string) => {
  const secret = process.env.JWT_SECRET;

  if (!secret) {
    throw new Error("JWT_SECRET not found");
  }
  return jwt.sign({ userId }, JWT_SECRET, {
    expiresIn: "7d",
  });
};

export const verifyToken = (token: string) => {
  const secret = process.env.JWT_SECRET;

  if (!secret) {
    throw new Error("JWT_SECRET not found");
  }
  return jwt.verify(token, JWT_SECRET) as { userId: string };
};