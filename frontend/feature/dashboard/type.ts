export type DashboardData = {
  id: number;
  title: string;
  description: string;
};

export type DashboardState = {
  data: DashboardData | null;
  loading: boolean;
  error: string | null;
};
