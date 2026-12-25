import {
  DollarSign,
  ShoppingBag,
  Users,
  TrendingUp,
  ArrowUpRight,
  ArrowDownRight,
} from "lucide-react";

const kpis = [
  {
    title: "Total Revenue",
    value: "৳1,24,500",
    change: "+12.5%",
    positive: true,
    icon: DollarSign,
  },
  {
    title: "Total Orders",
    value: "348",
    change: "+8.2%",
    positive: true,
    icon: ShoppingBag,
  },
  {
    title: "Active Customers",
    value: "1,290",
    change: "+5.4%",
    positive: true,
    icon: Users,
  },
  {
    title: "Conversion Rate",
    value: "3.24%",
    change: "-0.4%",
    positive: false,
    icon: TrendingUp,
  },
];

const revenueBars = [
  { day: "Mon", value: 45 },
  { day: "Tue", value: 70 },
  { day: "Wed", value: 55 },
  { day: "Thu", value: 90 },
  { day: "Fri", value: 65 },
  { day: "Sat", value: 85 },
  { day: "Sun", value: 95 },
];

const recentOrders = [
  {
    id: "ORD-1042",
    customer: "Rahim Ahmed",
    items: "2 items",
    amount: "৳2,400",
    status: "Paid",
    date: "Dec 25, 2026",
  },
  {
    id: "ORD-1041",
    customer: "Nusrat Jahan",
    items: "1 item",
    amount: "৳1,150",
    status: "Shipped",
    date: "Dec 25, 2026",
  },
  {
    id: "ORD-1040",
    customer: "Karim Hossain",
    items: "4 items",
    amount: "৳4,800",
    status: "Pending",
    date: "Dec 24, 2026",
  },
  {
    id: "ORD-1039",
    customer: "Tania Islam",
    items: "1 item",
    amount: "৳890",
    status: "Paid",
    date: "Dec 24, 2026",
  },
  {
    id: "ORD-1038",
    customer: "Sajib Mia",
    items: "3 items",
    amount: "৳3,200",
    status: "Cancelled",
    date: "Dec 23, 2026",
  },
];

const topProducts = [
  { name: "Cotton Oversized Tee", sales: "124 sold", revenue: "৳62,000" },
  { name: "Classic Denim Jacket", sales: "48 sold", revenue: "৳96,000" },
  { name: "Leather Crossbody Bag", sales: "36 sold", revenue: "৳54,000" },
  { name: "Minimalist Sneakers", sales: "29 sold", revenue: "৳72,500" },
];

const statusBadge: Record<string, string> = {
  Paid: "bg-emerald-50 text-emerald-700 border-emerald-200",
  Shipped: "bg-blue-50 text-blue-700 border-blue-200",
  Pending: "bg-amber-50 text-amber-700 border-amber-200",
  Cancelled: "bg-rose-50 text-rose-700 border-rose-200",
};

export default function DashboardPage() {
  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-slate-900">
            Dashboard Overview
          </h1>
          <p className="text-sm text-slate-500 mt-0.5">
            Here&apos;s what&apos;s happening with your store today.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <button className="px-3.5 py-2 text-sm font-medium bg-white border border-slate-200 rounded-lg text-slate-700 hover:bg-slate-50">
            Export CSV
          </button>
          <button className="px-3.5 py-2 text-sm font-medium bg-slate-900 text-white rounded-lg hover:bg-slate-800">
            + Add Product
          </button>
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
        {kpis.map((kpi) => {
          const Icon = kpi.icon;
          return (
            <div
              key={kpi.title}
              className="bg-white border border-slate-200 rounded-xl p-5 shadow-sm"
            >
              <div className="flex items-center justify-between">
                <span className="text-sm font-medium text-slate-500">
                  {kpi.title}
                </span>
                <div className="p-2 rounded-lg bg-slate-50 text-slate-600">
                  <Icon className="w-4 h-4" />
                </div>
              </div>
              <div className="mt-3 text-2xl font-bold text-slate-900">
                {kpi.value}
              </div>
              <div className="mt-1.5 flex items-center gap-1 text-xs font-medium">
                {kpi.positive ? (
                  <span className="text-emerald-600 flex items-center">
                    <ArrowUpRight className="w-3.5 h-3.5" />
                    {kpi.change}
                  </span>
                ) : (
                  <span className="text-rose-600 flex items-center">
                    <ArrowDownRight className="w-3.5 h-3.5" />
                    {kpi.change}
                  </span>
                )}
                <span className="text-slate-400">from last month</span>
              </div>
            </div>
          );
        })}
      </div>

      {/* Revenue Overview + Top Products */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Static Bar Chart */}
        <div className="lg:col-span-2 bg-white border border-slate-200 rounded-xl p-6 shadow-sm">
          <div className="flex items-center justify-between mb-6">
            <div>
              <h2 className="font-semibold text-slate-900">Weekly Revenue</h2>
              <p className="text-xs text-slate-500">Last 7 days performance</p>
            </div>
            <span className="text-xs font-medium px-2.5 py-1 rounded-md bg-slate-100 text-slate-600">
              7 Days
            </span>
          </div>

          <div className="h-56 flex items-end justify-between gap-3 pt-4">
            {revenueBars.map((bar) => (
              <div
                key={bar.day}
                className="flex-1 flex flex-col items-center gap-2 h-full justify-end"
              >
                <div
                  className="w-full max-w-[44px] bg-slate-900 rounded-t-md hover:bg-slate-700 transition-colors"
                  style={{ height: `${bar.value}%` }}
                />
                <span className="text-xs text-slate-500 font-medium">
                  {bar.day}
                </span>
              </div>
            ))}
          </div>
        </div>

        {/* Top Products */}
        <div className="bg-white border border-slate-200 rounded-xl p-6 shadow-sm">
          <h2 className="font-semibold text-slate-900 mb-4">Top Products</h2>
          <div className="space-y-4">
            {topProducts.map((product) => (
              <div
                key={product.name}
                className="flex items-center justify-between gap-3 pb-3 border-b border-slate-100 last:border-0 last:pb-0"
              >
                <div className="min-w-0">
                  <p className="text-sm font-medium text-slate-900 truncate">
                    {product.name}
                  </p>
                  <p className="text-xs text-slate-500">{product.sales}</p>
                </div>
                <span className="text-sm font-semibold text-slate-900 shrink-0">
                  {product.revenue}
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Recent Orders Table */}
      <div className="bg-white border border-slate-200 rounded-xl shadow-sm overflow-hidden">
        <div className="px-6 py-4 border-b border-slate-200 flex items-center justify-between">
          <h2 className="font-semibold text-slate-900">Recent Orders</h2>
          <button className="text-xs font-medium text-slate-600 hover:text-slate-900">
            View all →
          </button>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm text-left">
            <thead className="bg-slate-50 text-slate-500 border-b border-slate-200">
              <tr>
                <th className="px-6 py-3 font-medium">Order ID</th>
                <th className="px-6 py-3 font-medium">Customer</th>
                <th className="px-6 py-3 font-medium">Items</th>
                <th className="px-6 py-3 font-medium">Amount</th>
                <th className="px-6 py-3 font-medium">Status</th>
                <th className="px-6 py-3 font-medium">Date</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {recentOrders.map((order) => (
                <tr
                  key={order.id}
                  className="hover:bg-slate-50 transition-colors"
                >
                  <td className="px-6 py-4 font-mono text-xs text-slate-700">
                    {order.id}
                  </td>
                  <td className="px-6 py-4 font-medium text-slate-900">
                    {order.customer}
                  </td>
                  <td className="px-6 py-4 text-slate-500">{order.items}</td>
                  <td className="px-6 py-4 font-medium text-slate-900">
                    {order.amount}
                  </td>
                  <td className="px-6 py-4">
                    <span
                      className={`inline-flex px-2.5 py-0.5 rounded-full text-xs font-medium border ${
                        statusBadge[order.status]
                      }`}
                    >
                      {order.status}
                    </span>
                  </td>
                  <td className="px-6 py-4 text-slate-500">{order.date}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
