import { createSlice, PayloadAction } from "@reduxjs/toolkit";
import { DashboardData, DashboardState } from "./type";

const initialState: DashboardState = {
  data: null,
  loading: false,
  error: null,
};

const dashboardSlice = createSlice({
  name: "dashboard",
  initialState,
  reducers: {
    setDashboardData(state, action: PayloadAction<DashboardData>) {
      state.data = action.payload;
    },
    setLoading(state, action: PayloadAction<boolean>) {
      state.loading = action.payload;
    },
    setError(state, action: PayloadAction<string | null>) {
      state.error = action.payload;
    },
  },
});

export const { setDashboardData, setLoading, setError } =
  dashboardSlice.actions;

export default dashboardSlice.reducer;
