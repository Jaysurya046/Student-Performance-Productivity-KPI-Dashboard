import React from 'react';
import { Bar } from 'react-chartjs-2';
import {
    Chart as ChartJS,
    CategoryScale,
    LinearScale,
    BarElement,
    Title,
    Tooltip,
    Legend,
} from 'chart.js';

ChartJS.register(
    CategoryScale,
    LinearScale,
    BarElement,
    Title,
    Tooltip,
    Legend
);

interface TrendData {
    week: number;
    daily_study_hours: number;
}

interface StudyHoursChartProps {
    data: TrendData[];
}

const StudyHoursChart: React.FC<StudyHoursChartProps> = ({ data }) => {
    const chartData = {
        labels: data.map(d => `Week ${d.week}`),
        datasets: [
            {
                label: 'Daily Study Hours',
                data: data.map(d => d.daily_study_hours),
                backgroundColor: 'rgba(168, 85, 247, 0.8)',
                borderColor: 'rgb(168, 85, 247)',
                borderWidth: 2,
                borderRadius: 8,
                hoverBackgroundColor: 'rgba(168, 85, 247, 1)',
            },
        ],
    };

    const options = {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                display: false,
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
                        return `Study Hours: ${context.parsed.y.toFixed(2)}`;
                    }
                }
            },
        },
        scales: {
            x: {
                grid: {
                    display: false,
                },
                ticks: {
                    font: {
                        size: 11,
                    },
                },
            },
            y: {
                beginAtZero: true,
                grid: {
                    color: 'rgba(0, 0, 0, 0.05)',
                },
                ticks: {
                    font: {
                        size: 11,
                    },
                },
            },
        },
    };

    return (
        <div className="glass-white rounded-2xl p-6 card-hover">
            <h2 className="text-xl font-bold text-gray-900 mb-4">
                Study Hours Distribution
            </h2>
            <div className="chart-container">
                <Bar data={chartData} options={options} />
            </div>
        </div>
    );
};

export default StudyHoursChart;
