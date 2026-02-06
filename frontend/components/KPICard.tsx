import React from 'react';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

interface KPICardProps {
    title: string;
    value: string | number;
    icon: React.ReactNode;
    trend?: number;
    suffix?: string;
    color?: 'blue' | 'green' | 'orange' | 'purple';
}

const KPICard: React.FC<KPICardProps> = ({
    title,
    value,
    icon,
    trend,
    suffix = '',
    color = 'blue'
}) => {
    const colorClasses = {
        blue: 'from-blue-500 to-blue-600',
        green: 'from-green-500 to-green-600',
        orange: 'from-orange-500 to-orange-600',
        purple: 'from-purple-500 to-purple-600',
    };

    const getTrendIcon = () => {
        if (!trend) return null;
        if (trend > 0) return <TrendingUp className="w-4 h-4 text-green-500" />;
        if (trend < 0) return <TrendingDown className="w-4 h-4 text-red-500" />;
        return <Minus className="w-4 h-4 text-gray-500" />;
    };

    const getTrendColor = () => {
        if (!trend) return '';
        return trend > 0 ? 'text-green-600' : trend < 0 ? 'text-red-600' : 'text-gray-600';
    };

    return (
        <div className="glass-white rounded-2xl p-6 card-hover">
            <div className="flex items-start justify-between mb-4">
                <div className={`p-3 rounded-xl bg-gradient-to-br ${colorClasses[color]} text-white`}>
                    {icon}
                </div>
                {trend !== undefined && (
                    <div className="flex items-center gap-1">
                        {getTrendIcon()}
                        <span className={`text-sm font-semibold ${getTrendColor()}`}>
                            {Math.abs(trend)}%
                        </span>
                    </div>
                )}
            </div>

            <h3 className="text-gray-600 text-sm font-medium mb-2">{title}</h3>

            <div className="flex items-baseline gap-1">
                <span className="text-3xl font-bold text-gray-900">
                    {value}
                </span>
                {suffix && (
                    <span className="text-lg text-gray-500 font-medium">
                        {suffix}
                    </span>
                )}
            </div>
        </div>
    );
};

export default KPICard;
