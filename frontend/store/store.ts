import { configureStore } from "@reduxjs/toolkit";
import { bastApi } from "./api/baseApi";
import dashboardSlice from "../feature/dashboard/dashboardSlice";
export const makeStore = () => {
  return configureStore({
    reducer: {
      dashboard: dashboardSlice,
      [bastApi.reducerPath]: bastApi.reducer,
    },
    middleware: (getDefaultMiddleware) =>
      getDefaultMiddleware().concat(bastApi.middleware),
  });
};
export type AppStore = ReturnType<typeof makeStore>;
export type RootState = ReturnType<AppStore["getState"]>;
export type AppDispatch = AppStore["dispatch"];
