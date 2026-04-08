import { PrismaClient } from "../../src/generated/prisma/client"
import { PrismaPg } from "@prisma/adapter-pg"


// Uses PostgreSQL adapter,Connects Prisma to Neon DB:
const adapter = new PrismaPg({
  connectionString: process.env.DATABASE_URL!,
})

//Prevents multiple DB connections in dev
//without this every file reload creates new connection, crashes app
const globalForPrisma = globalThis as unknown as {
  prisma: PrismaClient
}

//means:
//if already created → reuse it
// else → create new client
export const prisma =
  globalForPrisma.prisma ||
  new PrismaClient({ adapter })

// In dev → store globally (hot reload safe)
// In prod → no need (runs once)
if (process.env.NODE_ENV !== "production") {
  globalForPrisma.prisma = prisma
}