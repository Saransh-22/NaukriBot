import { motion } from "framer-motion";

export default function StatCard({
    title,
    value,
    icon: Icon,
    color = "text-blue-500",
}) {
    return (
        <motion.div
            whileHover={{ y: -5 }}
            className="rounded-2xl border border-zinc-800 bg-zinc-900 p-6"
        >
            <div className="flex items-center justify-between">
                <div>
                    <p className="text-sm text-zinc-400">
                        {title}
                    </p>
                    <h2 className="mt-3 text-3xl font-bold">
                        {value}
                    </h2>
                </div>
                <Icon
                    className={color}
                    size={34}
                />
            </div>
        </motion.div>
    );
}