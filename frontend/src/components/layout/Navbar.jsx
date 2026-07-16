import { Bell, Search, UserCircle2 } from "lucide-react";

export default function Navbar() {
  return (
    <header className="flex h-16 items-center justify-between border-b border-zinc-800 bg-zinc-950 px-6">
      <div className="relative w-96">
        <Search
          size={18}
          className="absolute left-3 top-3 text-zinc-500"
        />
        <input
          type="text"
          placeholder="Search jobs..."
          className="w-full rounded-lg bg-zinc-900 py-2 pl-10 pr-4 outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>
      <div className="flex items-center gap-5">
        <Bell className="cursor-pointer" />
        <UserCircle2 size={34} />
      </div>
    </header>
  );
}