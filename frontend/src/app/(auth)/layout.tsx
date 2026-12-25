import { Store, ShieldCheck, Zap, BarChart3 } from "lucide-react";

const highlights = [
  {
    icon: Zap,
    title: "Fast multi-tenant storefronts",
    desc: "Launch and manage custom stores from one unified dashboard.",
  },
  {
    icon: ShieldCheck,
    title: "Hardened authentication",
    desc: "HttpOnly session cookies with strict role-based access control.",
  },
  {
    icon: BarChart3,
    title: "Real-time store analytics",
    desc: "Track revenue, orders, and low-stock alerts as they happen.",
  },
];

export default function AuthLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <div className="min-h-screen bg-[#f8fafc] grid lg:grid-cols-2">
      {/* Left Brand Panel (Desktop) */}
      <div className="hidden lg:flex flex-col justify-between bg-slate-900 text-white p-12 relative overflow-hidden">
        <div className="absolute -top-24 -left-24 w-96 h-96 rounded-full bg-slate-800/60 blur-3xl pointer-events-none" />
        <div className="absolute -bottom-24 -right-24 w-96 h-96 rounded-full bg-slate-700/40 blur-3xl pointer-events-none" />

        <div className="relative z-10 flex items-center gap-2.5">
          <div className="w-9 h-9 rounded-xl bg-white text-slate-900 flex items-center justify-center shadow-sm">
            <Store className="w-4 h-4" />
          </div>
          <span className="font-bold text-lg tracking-tight">ShopPulse</span>
        </div>

        <div className="relative z-10 space-y-8 max-w-md">
          <div>
            <h1 className="text-3xl font-bold tracking-tight leading-tight">
              Run your entire e-commerce operation from one place.
            </h1>
            <p className="text-slate-400 text-sm mt-3 leading-relaxed">
              Manage products, fulfill orders, and scale multiple storefronts
              with a modern SaaS dashboard built for speed.
            </p>
          </div>

          <div className="space-y-4">
            {highlights.map((item) => {
              const Icon = item.icon;
              return (
                <div key={item.title} className="flex items-start gap-3">
                  <div className="w-9 h-9 rounded-lg bg-white/10 border border-white/10 flex items-center justify-center shrink-0">
                    <Icon className="w-4 h-4 text-slate-200" />
                  </div>
                  <div>
                    <p className="text-sm font-medium text-white">
                      {item.title}
                    </p>
                    <p className="text-xs text-slate-400 mt-0.5">{item.desc}</p>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        <p className="relative z-10 text-xs text-slate-500">
          © 2027 ShopPulse. All rights reserved.
        </p>
      </div>

      {/* Right Form Panel */}
      <div className="flex flex-col items-center justify-center p-6 sm:p-10">
        {/* Mobile Brand Header */}
        <div className="lg:hidden flex items-center gap-2 mb-8">
          <div className="w-9 h-9 rounded-xl bg-slate-900 text-white flex items-center justify-center">
            <Store className="w-4 h-4" />
          </div>
          <span className="font-bold text-lg tracking-tight text-slate-900">
            ShopPulse
          </span>
        </div>

        <div className="w-full max-w-md">{children}</div>
      </div>
    </div>
  );
}
