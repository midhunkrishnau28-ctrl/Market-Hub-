# E-Commerce Platform Design Guidelines

## Design Approach: Reference-Based
Drawing inspiration from Amazon, Flipkart, and Shopify's proven e-commerce patterns, optimized for multi-category browsing and conversion-focused user flows.

## Core Design Principles
- **Trust & Clarity**: Clean layouts with clear product information and pricing
- **Efficiency**: Quick access to categories, filters, and cart
- **Visual Hierarchy**: Product images dominate, supported by essential details
- **Scan-ability**: Grid-based layouts for easy product comparison

## Typography System
**Font Stack**: Inter (via Google Fonts CDN)
- **Headings**: 
  - H1: text-3xl md:text-4xl font-bold (Page titles, category headers)
  - H2: text-2xl md:text-3xl font-semibold (Section headers)
  - H3: text-xl font-semibold (Product names, subsections)
- **Body Text**: 
  - Primary: text-base font-normal (Product descriptions, content)
  - Small: text-sm (Metadata, labels, helper text)
  - Tiny: text-xs (Badges, tags, fine print)
- **Pricing**: text-xl md:text-2xl font-bold (Current price), text-sm line-through (Original price)

## Layout System
**Spacing Units**: Tailwind 2, 3, 4, 6, 8, 12, 16 units
- Container max-width: max-w-7xl
- Section padding: py-6 md:py-12
- Component gaps: gap-4 to gap-8
- Card padding: p-4 to p-6

**Grid System**:
- Product grids: grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5
- Category tiles: grid-cols-2 md:grid-cols-4 lg:grid-cols-6
- Mobile-first, always single column on mobile for product details

## Page-Specific Layouts

### Homepage
- **Header**: Fixed top navigation with logo, search bar (takes 50% width on desktop), category dropdown, cart icon with badge, user account menu
- **Category Banner Section**: Horizontal scrollable category chips with icons (8-12 visible categories)
- **Hero Carousel**: Full-width rotating promotional banners (aspect-ratio-[21/9] on desktop, aspect-ratio-video on mobile) showcasing deals and featured products
- **Category Grid**: 2x3 on mobile, 3x4 on desktop with category images and titles
- **Deal Sections**: Multiple product grids titled "Today's Deals", "Trending Now", "New Arrivals" - each showing 8-12 products
- **Footer**: Multi-column (grid-cols-2 md:grid-cols-4) with links, customer service, company info, app download badges

### Product Listing Page
**Layout Structure**: Sidebar + Main Content
- **Sidebar (Left)**: w-64 hidden on mobile, visible lg:block
  - Filters: Collapsible sections with checkboxes (Category, Price Range, Brand, Rating, Availability)
  - Each filter group has heading text-sm font-semibold with space-y-3 for options
- **Main Content**: flex-1
  - Breadcrumbs at top (text-sm)
  - Sort bar: flex justify-between with results count and dropdown
  - Product grid with infinite scroll or pagination
  - Mobile filter button opens modal overlay

**Product Cards**:
- aspect-ratio-square image container
- Product name (text-sm font-medium, line-clamp-2)
- Star rating (★★★★☆ + review count)
- Price display (prominent current price + strikethrough original)
- Quick "Add to Cart" button on hover (desktop)
- Wishlist heart icon (top-right absolute position)
- Spacing: p-3 with gap-2 for elements

### Product Detail Page
**Layout**: Two-column on desktop (grid-cols-1 lg:grid-cols-2)
- **Left Column**: Image gallery with main image + thumbnail strip (grid-cols-4 to grid-cols-6)
- **Right Column**: 
  - Product title (text-2xl font-bold)
  - Rating summary with bar charts
  - Price section (large, bold)
  - Size/variant selector (button group)
  - Quantity selector (- number +)
  - Dual CTAs: "Add to Cart" (outline) + "Buy Now" (solid) - both full-width on mobile
  - Feature bullets with checkmarks
  - Delivery info section
  - Return policy badge
- **Below**: Full-width tabs for Description, Specifications, Reviews (each review shows rating stars, reviewer name, date, verified badge, helpful votes)

### Shopping Cart
**Side Panel or Full Page**: 
- Cart header with item count
- List of cart items (each item: thumbnail, name, price, quantity controls, remove button)
- Sticky bottom summary: Subtotal, taxes, delivery, total with "Proceed to Checkout" CTA
- "Continue Shopping" link
- Empty cart state with illustration placeholder and CTA to browse

### Checkout Flow
**Multi-step Progress**: Step indicators at top (Shipping → Payment → Review)
- Forms with clear labels, validation states
- Saved addresses in card format with radio selection
- Payment method cards (credit/debit, UPI, COD) with icons
- Order summary sidebar (sticky on desktop)

### User Dashboard
**Sidebar Navigation**: My Orders, Profile, Addresses, Wishlist, Reviews
- Orders: Table/card view with order number, date, status badges, track button
- Each section uses consistent card layouts with max-w-4xl

### Chatbot Interface
**Fixed Bottom-Right**: 
- Floating action button (w-14 h-14 rounded-full shadow-lg)
- Expands to chat window (w-96 h-[600px]) with header, message list, input field
- Messages alternate left (bot) and right (user) alignment
- Quick reply chips below bot messages

## Component Library

### Navigation
- Mega menu dropdown for categories (opens on hover, grid layout showing subcategories)
- Mobile: Hamburger opens full-screen overlay with category accordion

### Buttons
- Primary CTA: px-6 py-3 text-base font-semibold rounded-lg
- Secondary: Same sizing with border
- Icon buttons: w-10 h-10 rounded-full for wishlist, share
- Pill badges: px-3 py-1 text-xs rounded-full for "Sale", "New", "Out of Stock"

### Form Elements
- Input fields: px-4 py-2.5 border rounded-lg with focus states
- Search bar: Prominent with rounded-full style, search icon left, clear icon right
- Checkboxes/Radio: Custom styled, 16x16px
- Select dropdowns: Chevron icon, max-height with scroll for long lists

### Cards & Containers
- All cards: rounded-lg with subtle border or shadow
- Product cards: hover transforms (scale-105 on hover for desktop)
- Category cards: aspect-ratio-square with overlay text

### Icons
**Heroicons (CDN)** for all UI elements:
- Shopping cart, heart (wishlist), user, search, filter, star (ratings), truck (delivery), shield (secure), check circle, x circle, chevrons for navigation

### Data Display
- Star ratings: Visual stars + numeric (4.5/5)
- Progress bars for ratings distribution (h-2 rounded-full)
- Badges: Inline for product tags, status indicators
- Price: Emphasize savings with percentage badge when applicable

### Overlays
- Filters modal (mobile): Full-screen with apply/reset footer
- Chatbot: Slide-up animation from bottom-right
- Quick view: Product card modal on desktop
- Image lightbox: Click product images to expand

## Images
**Hero Carousel**: 3-5 high-quality banner images showcasing seasonal sales, new collections, featured products. Aspect ratio 21:9 on desktop, 16:9 on mobile.

**Category Tiles**: Representative images for each category (person wearing fashion, fresh vegetables, electronics device, etc.). Square aspect ratio.

**Product Images**: High-quality white/neutral background product photography. Multiple angles in detail page gallery.

**Empty States**: Use SVG illustrations for empty cart, no search results, no orders yet.

**Trust Badges**: Payment method icons, security badges in footer and checkout.

## Accessibility & Polish
- All interactive elements have clear focus states
- Consistent spacing rhythm throughout (multiples of 4)
- Loading skeletons for product grids
- Toast notifications for cart actions
- Form validation with inline error messages
- ARIA labels for icon-only buttons
- Keyboard navigation support for filters and menus