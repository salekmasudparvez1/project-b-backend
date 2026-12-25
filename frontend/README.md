This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app).

## Getting Started

src/app/
├── (marketing)/                 # Public SaaS site (yourbrand.com)
│   ├── layout.tsx               # SaaS navbar & footer
│   ├── page.tsx                 # / (Landing page)
│   ├── pricing/page.tsx         # /pricing
│   ├── features/page.tsx        # /features
│   ├── templates/page.tsx       # /templates
│   ├── contact/page.tsx         # /contact
│   └── legal/
│       ├── privacy/page.tsx     # /legal/privacy
│       └── terms/page.tsx       # /legal/terms
│
├── (auth)/                      # Auth flow (no navbar/sidebar)
│   ├── layout.tsx
│   ├── login/page.tsx           # /login
│   ├── register/page.tsx        # /register
│   ├── forgot-password/page.tsx # /forgot-password
│   └── onboarding/page.tsx      # /onboarding (create first store)
│
├── (dashboard)/                 # Merchant Admin Panel (/dashboard/...)
│   ├── layout.tsx               # Sidebar + topbar (auth-protected)
│   └── dashboard/
│       ├── page.tsx             # /dashboard (overview & KPIs)
│       ├── stores/              # Multi-store switcher (if allowed)
│       │   └── page.tsx
│       ├── products/
│       │   ├── page.tsx         # /dashboard/products (list/table)
│       │   ├── new/page.tsx     # /dashboard/products/new
│       │   └── [id]/page.tsx    # /dashboard/products/[id] (edit)
│       ├── categories/
│       │   └── page.tsx         # /dashboard/categories
│       ├── orders/
│       │   ├── page.tsx         # /dashboard/orders
│       │   └── [id]/page.tsx    # /dashboard/orders/[id] (fulfillment, invoice)
│       ├── customers/
│       │   ├── page.tsx         # /dashboard/customers
│       │   └── [id]/page.tsx
│       ├── marketing/
│       │   ├── coupons/page.tsx # /dashboard/marketing/coupons
│       │   └── campaigns/page.tsx
│       ├── analytics/
│       │   └── page.tsx         # /dashboard/analytics
│       ├── appearance/
│       │   ├── page.tsx         # /dashboard/appearance (theme/banners)
│       │   └── pages/page.tsx   # /dashboard/appearance/pages (CMS)
│       ├── billing/
│       │   └── page.tsx         # /dashboard/billing (SaaS subscription plan)
│       └── settings/
│           ├── page.tsx         # /dashboard/settings (store info, logo)
│           ├── domains/page.tsx # /dashboard/settings/domains (custom domain)
│           ├── payments/page.tsx# /dashboard/settings/payments (Nagad/bKash/SSLCommerz/Stripe)
│           ├── shipping/page.tsx# /dashboard/settings/shipping (zones, courier APIs)
│           └── staff/page.tsx   # /dashboard/settings/staff (roles/permissions)
│
├── (storefront)/                # Customer-facing store
│   └── store/[storeSlug]/       # Middleware rewrites subdomains here
│       ├── layout.tsx           # Merchant's custom theme, header, footer
│       ├── page.tsx             # Home / featured products
│       ├── products/
│       │   ├── page.tsx         # All products + filters/search
│       │   └── [slug]/page.tsx  # Product detail page (PDP)
│       ├── categories/
│       │   └── [slug]/page.tsx  # Category listing
│       ├── cart/page.tsx        # /cart
│       ├── checkout/page.tsx    # /checkout
│       ├── order-status/
│       │   └── [orderId]/page.tsx # Tracking & confirmation
│       ├── account/             # Customer account on that store
│       │   ├── login/page.tsx
│       │   ├── orders/page.tsx
│       │   └── profile/page.tsx
│       └── [pageSlug]/page.tsx  # Custom pages (About, Return Policy)
│
├── (super-admin)/               # Optional: Platform owner panel
│   └── admin/
│       ├── layout.tsx
│       ├── page.tsx             # Platform MRR, active stores
│       ├── stores/page.tsx      # Suspend/approve merchant stores
│       ├── users/page.tsx
│       └── plans/page.tsx       # Manage SaaS tiers
│
├── api/                         # Next.js Route Handlers (only if needed)
│   └── auth/...
├── layout.tsx                   # Root HTML/body layout
├── not-found.tsx
└── middleware.ts                # Subdomain & custom domain rewriting

First, run the development server:

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
# or
bun dev
```

Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

You can start editing the page by modifying `app/page.tsx`. The page auto-updates as you edit the file.

This project uses [`next/font`](https://nextjs.org/docs/app/building-your-application/optimizing/fonts) to automatically optimize and load [Geist](https://vercel.com/font), a new font family for Vercel.

## Learn More

To learn more about Next.js, take a look at the following resources:

- [Next.js Documentation](https://nextjs.org/docs) - learn about Next.js features and API.
- [Learn Next.js](https://nextjs.org/learn) - an interactive Next.js tutorial.

You can check out [the Next.js GitHub repository](https://github.com/vercel/next.js) - your feedback and contributions are welcome!

## Deploy on Vercel

The easiest way to deploy your Next.js app is to use the [Vercel Platform](https://vercel.com/new?utm_medium=default-template&filter=next.js&utm_source=create-next-app&utm_campaign=create-next-app-readme) from the creators of Next.js.

Check out our [Next.js deployment documentation](https://nextjs.org/docs/app/building-your-application/deploying) for more details.
