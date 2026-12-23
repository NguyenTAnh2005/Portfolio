import axios from "axios";
import { BE_URL } from "@/constants/api";

const baseAPIConfig = {
  baseURL: BE_URL,
  timeout: 15000,
};

export const authApi = axios.create(baseAPIConfig);
