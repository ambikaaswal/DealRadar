// to be deleted later (temporary)
import express from "express";
import { authMiddleware, AuthRequest } from "../middlewares/auth.middleware";

const router = express.Router();

router.get("/me", authMiddleware, (req: AuthRequest, res) => {
  return res.json({
    success: true,
    data: {
      userId: req.userId
    }
  });
});

export default router;