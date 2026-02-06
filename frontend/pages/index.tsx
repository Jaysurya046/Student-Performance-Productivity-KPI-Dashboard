import React, { useEffect, useState } from 'react';
import Head from 'next/head';
import {
    GraduationCap,
    TrendingUp,
    Clock,
    Target,
    Users,
    BookOpen,
    Filter,
    RefreshCw
} from 'lucide-react';
import KPICard from '../components/KPICard';
import PerformanceTrendChart from '../components/PerformanceTrendChart';
import StudyHoursChart from '../components/StudyHoursChart';
import RiskDistributionChart from '../components/RiskDistributionChart';
import AIPredictionPanel from '../components/AIPredictionPanel';
import { apiService, KPIData, TrendData, SubjectData } from '../services/api';

export default function Home() {
    const [kpis, setKpis] = useState<KPIData | null>(null);
    const [trends, setTrends] = useState<TrendData[]>([]);
    const [subjects, setSubjects] = useState<SubjectData[]>([]);
    const [selectedSubject, setSelectedSubject] = useState<string>('all');
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);
    const [aiPrediction, setAiPrediction] = useState<any>(null);

    const loadData = async () => {
        try {
            setLoading(true);
            setError(null);

            // Load KPIs
            const kpiData = await apiService.getKPIs();
            setKpis(kpiData);

            // Load trends
            const trendData = await apiService.getTrends(
                selectedSubject === 'all' ? undefined : selectedSubject
            );
            setTrends(trendData);

            // Load subjects
            const subjectData = await apiService.getSubjects();
            setSubjects(subjectData);

            // Generate sample AI prediction
            if (trendData.length > 0) {
                const latestWeek = trendData[trendData.length - 1];

                try {
                    const perfPrediction = await apiService.predictPerformance({
                        attendance_percentage: latestWeek.attendance_percentage,
                        daily_study_hours: latestWeek.daily_study_hours,
                        assignment_completion_rate: kpiData.completion_rate,
                        quiz_score: latestWeek.quiz_score,
                        exam_score: latestWeek.exam_score,
                        goals_achieved: 3,
                        days_active: 5,
                        study_consistency: 0.8,
                        performance_trend_slope: 0.5,
                        engagement_score: latestWeek.engagement_score,
                        study_efficiency: 20,
                        week: latestWeek.week + 1,
                    });

                    const riskPrediction = await apiService.predictRisk({
                        attendance_percentage: latestWeek.attendance_percentage,
                        daily_study_hours: latestWeek.daily_study_hours,
                        assignment_completion_rate: kpiData.completion_rate,
                        quiz_score: latestWeek.quiz_score,
                        exam_score: latestWeek.exam_score,
                        goals_achieved: 3,
                        days_active: 5,
                        study_consistency: 0.8,
                        performance_trend_slope: 0.5,
                        engagement_score: latestWeek.engagement_score,
                        study_efficiency: 20,
                        week: latestWeek.week + 1,
                    });

                    setAiPrediction({
                        ...perfPrediction,
                        ...riskPrediction,
                    });
                } catch (predError) {
                    console.error('Prediction error:', predError);
                }
            }

            setLoading(false);
        } catch (err: any) {
            console.error('Error loading data:', err);
            setError(err.message || 'Failed to load data. Please ensure the backend is running.');
            setLoading(false);
        }
    };

    useEffect(() => {
        loadData();
    }, [selectedSubject]);

    if (loading && !kpis) {
        return (
            <div className="min-h-screen flex items-center justify-center">
                <div className="text-center">
                    <div className="loading-shimmer w-16 h-16 rounded-full mx-auto mb-4"></div>
                    <p className="text-white text-lg font-medium">Loading dashboard...</p>
                </div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="min-h-screen flex items-center justify-center p-4">
                <div className="glass-white rounded-2xl p-8 max-w-md text-center">
                    <div className="text-red-500 text-5xl mb-4">⚠️</div>
                    <h2 className="text-2xl font-bold text-gray-900 mb-2">Connection Error</h2>
                    <p className="text-gray-600 mb-6">{error}</p>
                    <button
                        onClick={loadData}
                        className="px-6 py-3 bg-gradient-to-r from-purple-500 to-purple-600 text-white rounded-xl font-semibold hover:shadow-lg transition-all"
                    >
                        Retry Connection
                    </button>
                </div>
            </div>
        );
    }

    return (
        <>
            <Head>
                <title>Student Performance Analytics Dashboard</title>
                <meta name="viewport" content="width=device-width, initial-scale=1" />
            </Head>

            <main className="min-h-screen p-4 md:p-8">
                <div className="max-w-7xl mx-auto">
                    {/* Header */}
                    <div className="mb-8 animate-fade-in">
                        <div className="flex items-center justify-between mb-4">
                            <div className="flex items-center gap-3">
                                <div className="p-3 rounded-2xl bg-white shadow-lg">
                                    <GraduationCap className="w-8 h-8 text-purple-600" />
                                </div>
                                <div>
                                    <h1 className="text-3xl md:text-4xl font-bold text-white">
                                        Student Performance Analytics
                                    </h1>
                                    <p className="text-purple-100 mt-1">
                                        AI-Powered Insights & Predictions
                                    </p>
                                </div>
                            </div>

                            <button
                                onClick={loadData}
                                className="glass-white p-3 rounded-xl hover:shadow-lg transition-all"
                                title="Refresh Data"
                            >
                                <RefreshCw className="w-5 h-5 text-gray-700" />
                            </button>
                        </div>

                        {/* Filters */}
                        <div className="glass-white rounded-xl p-4 flex items-center gap-4">
                            <Filter className="w-5 h-5 text-gray-600" />
                            <select
                                value={selectedSubject}
                                onChange={(e) => setSelectedSubject(e.target.value)}
                                className="flex-1 bg-transparent border-none outline-none text-gray-700 font-medium cursor-pointer"
                            >
                                <option value="all">All Subjects</option>
                                {subjects.map((subject) => (
                                    <option key={subject.subject} value={subject.subject}>
                                        {subject.subject}
                                    </option>
                                ))}
                            </select>
                        </div>
                    </div>

                    {/* KPI Cards */}
                    {kpis && (
                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8 animate-slide-up">
                            <KPICard
                                title="Attendance Rate"
                                value={kpis.attendance_percentage.toFixed(1)}
                                suffix="%"
                                icon={<Users className="w-6 h-6" />}
                                color="green"
                                trend={2.5}
                            />
                            <KPICard
                                title="Avg Study Hours"
                                value={kpis.avg_study_hours.toFixed(1)}
                                suffix="hrs/day"
                                icon={<Clock className="w-6 h-6" />}
                                color="blue"
                                trend={1.2}
                            />
                            <KPICard
                                title="Performance Index"
                                value={kpis.performance_index.toFixed(1)}
                                suffix="/100"
                                icon={<TrendingUp className="w-6 h-6" />}
                                color="purple"
                                trend={3.8}
                            />
                            <KPICard
                                title="Completion Rate"
                                value={kpis.completion_rate.toFixed(1)}
                                suffix="%"
                                icon={<Target className="w-6 h-6" />}
                                color="orange"
                                trend={-0.5}
                            />
                        </div>
                    )}

                    {/* Charts Grid */}
                    <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
                        {/* Performance Trends - Takes 2 columns */}
                        <div className="lg:col-span-2 animate-slide-up" style={{ animationDelay: '0.1s' }}>
                            <PerformanceTrendChart data={trends} />
                        </div>

                        {/* AI Predictions */}
                        <div className="animate-slide-up" style={{ animationDelay: '0.2s' }}>
                            {aiPrediction ? (
                                <AIPredictionPanel prediction={aiPrediction} />
                            ) : (
                                <div className="glass-white rounded-2xl p-6 h-full flex items-center justify-center">
                                    <p className="text-gray-500">Loading predictions...</p>
                                </div>
                            )}
                        </div>
                    </div>

                    {/* Second Row Charts */}
                    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
                        <div className="animate-slide-up" style={{ animationDelay: '0.3s' }}>
                            <StudyHoursChart data={trends} />
                        </div>

                        <div className="animate-slide-up" style={{ animationDelay: '0.4s' }}>
                            {kpis && (
                                <RiskDistributionChart distribution={kpis.risk_distribution} />
                            )}
                        </div>
                    </div>

                    {/* Subject Performance Table */}
                    <div className="glass-white rounded-2xl p-6 animate-slide-up" style={{ animationDelay: '0.5s' }}>
                        <div className="flex items-center gap-2 mb-6">
                            <BookOpen className="w-6 h-6 text-purple-600" />
                            <h2 className="text-xl font-bold text-gray-900">
                                Subject-wise Performance
                            </h2>
                        </div>

                        <div className="overflow-x-auto">
                            <table className="w-full">
                                <thead>
                                    <tr className="border-b border-gray-200">
                                        <th className="text-left py-3 px-4 text-sm font-semibold text-gray-700">
                                            Subject
                                        </th>
                                        <th className="text-right py-3 px-4 text-sm font-semibold text-gray-700">
                                            Avg Score
                                        </th>
                                        <th className="text-right py-3 px-4 text-sm font-semibold text-gray-700">
                                            Study Hours
                                        </th>
                                        <th className="text-right py-3 px-4 text-sm font-semibold text-gray-700">
                                            Attendance
                                        </th>
                                        <th className="text-right py-3 px-4 text-sm font-semibold text-gray-700">
                                            Students
                                        </th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {subjects.map((subject, index) => (
                                        <tr
                                            key={subject.subject}
                                            className="border-b border-gray-100 hover:bg-gray-50 transition-colors"
                                        >
                                            <td className="py-3 px-4 font-medium text-gray-900">
                                                {subject.subject}
                                            </td>
                                            <td className="py-3 px-4 text-right">
                                                <span className={`font-semibold ${subject.avg_score >= 80
                                                        ? 'text-green-600'
                                                        : subject.avg_score >= 60
                                                            ? 'text-orange-600'
                                                            : 'text-red-600'
                                                    }`}>
                                                    {subject.avg_score.toFixed(1)}
                                                </span>
                                            </td>
                                            <td className="py-3 px-4 text-right text-gray-700">
                                                {subject.avg_study_hours.toFixed(1)} hrs
                                            </td>
                                            <td className="py-3 px-4 text-right text-gray-700">
                                                {subject.avg_attendance.toFixed(1)}%
                                            </td>
                                            <td className="py-3 px-4 text-right text-gray-700">
                                                {subject.student_count}
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    </div>

                    {/* Footer */}
                    <div className="mt-8 text-center text-white text-sm opacity-75">
                        <p>Powered by AI & Machine Learning | Real-time Analytics Dashboard</p>
                    </div>
                </div>
            </main>
        </>
    );
}
