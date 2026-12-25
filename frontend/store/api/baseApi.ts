import { createApi, fetchBaseQuery } from "@reduxjs/toolkit/query/react";

export const bastApi = createApi({
  reducerPath: "api",
  baseQuery: fetchBaseQuery({
    baseUrl: process.env.NEXT_PUBLIC_API_URL,
    credentials: "include",
  }),
  tagTypes: ["Products", "Orders", "Store"],
  endpoints: () => ({}),
});
