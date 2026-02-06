import React from 'react';
import { Doughnut } from 'react-chartjs-2';
import {
    Chart as ChartJS,
    ArcElement,
    Tooltip,
    Legend,
} from 'chart.js';

ChartJS.register(ArcElement, Tooltip, Legend);

interface RiskDistribution {
    low?: number;
    medium?: number;
    high?: number;
}

interface RiskDistributionChartProps {
    distribution: RiskDistribution;
}

const RiskDistributionChart: React.FC<RiskDistributionChartProps> = ({ distribution }) => {
    const total = (distribution.low || 0) + (distribution.medium || 0) + (distribution.high || 0);

    const chartData = {
        labels: ['Low Risk', 'Medium Risk', 'High Risk'],
        datasets: [
            {
                data: [
                    distribution.low || 0,
                    distribution.medium || 0,
                    distribution.high || 0,
                ],
                backgroundColor: [
                    'rgba(34, 197, 94, 0.8)',
                    'rgba(251, 146, 60, 0.8)',
                    'rgba(239, 68, 68, 0.8)',
                ],
                borderColor: [
                    'rgb(34, 197, 94)',
                    'rgb(251, 146, 60)',
                    'rgb(239, 68, 68)',
                ],
                borderWidth: 2,
                hoverOffset: 10,
            },
        ],
    };

    const options = {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                position: 'bottom' as const,
                labels: {
                    usePointStyle: true,
                    padding: 15,
                    font: {
                        size: 12,
                        weight: '600' as const,
                    },
                },
            },
            tooltip: {
                backgroundColor: 'rgba(0, 0, 0, 0.8)',
                padding: 12,
                borderColor: 'rgba(255, 255, 255, 0.2)',
                borderWidth: 1,
                titleFont: {
                    size: 14,
                    weight: 'bold' as const,
                },
                bodyFont: {
                    size: 13,
                },
                callbacks: {
                    label: function (context: any) {
                        const value = context.parsed;
                        const percentage = total > 0 ? ((value / total) * 100).toFixed(1) : 0;
                        return `${context.label}: ${value} (${percentage}%)`;
                    }
                }
            },
        },
    };

    return (
        <div className="glass-white rounded-2xl p-6 card-hover">
            <h2 className="text-xl font-bold text-gray-900 mb-4">
                Risk Distribution
            </h2>
            <div className="chart-container">
                <Doughnut data={chartData} options={options} />
            </div>
            <div className="mt-6 grid grid-cols-3 gap-4">
                <div className="text-center">
                    <div className="text-2xl font-bold text-green-600">
                        {distribution.low || 0}
                    </div>
                    <div className="text-xs text-gray-600 mt-1">Low Risk</div>
                </div>
                <div className="text-center">
                    <div className="text-2xl font-bold text-orange-600">
                        {distribution.medium || 0}
                    </div>
                    <div className="text-xs text-gray-600 mt-1">Medium Risk</div>
                </div>
                <div className="text-center">
                    <div className="text-2xl font-bold text-red-600">
                        {distribution.high || 0}
                    </div>
                    <div className="text-xs text-gray-600 mt-1">High Risk</div>
                </div>
            </div>
        </div>
    );
};

export default RiskDistributionChart;
