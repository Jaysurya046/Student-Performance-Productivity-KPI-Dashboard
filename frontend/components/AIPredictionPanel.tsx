import React from 'react';
import { AlertTriangle, CheckCircle, AlertCircle } from 'lucide-react';

interface AIPrediction {
    predicted_score?: number;
    predicted_risk?: string;
    confidence?: string;
    probabilities?: {
        low?: number;
        medium?: number;
        high?: number;
    };
}

interface AIPredictionPanelProps {
    prediction: AIPrediction;
}

const AIPredictionPanel: React.FC<AIPredictionPanelProps> = ({ prediction }) => {
    const getRiskIcon = (risk?: string) => {
        switch (risk) {
            case 'low':
                return <CheckCircle className="w-6 h-6 text-green-500" />;
            case 'medium':
                return <AlertCircle className="w-6 h-6 text-orange-500" />;
            case 'high':
                return <AlertTriangle className="w-6 h-6 text-red-500" />;
            default:
                return <AlertCircle className="w-6 h-6 text-gray-500" />;
        }
    };

    const getRiskColor = (risk?: string) => {
        switch (risk) {
            case 'low':
                return 'bg-green-50 border-green-200';
            case 'medium':
                return 'bg-orange-50 border-orange-200';
            case 'high':
                return 'bg-red-50 border-red-200';
            default:
                return 'bg-gray-50 border-gray-200';
        }
    };

    const getRiskTextColor = (risk?: string) => {
        switch (risk) {
            case 'low':
                return 'text-green-700';
            case 'medium':
                return 'text-orange-700';
            case 'high':
                return 'text-red-700';
            default:
                return 'text-gray-700';
        }
    };

    return (
        <div className="glass-white rounded-2xl p-6 card-hover">
            <div className="flex items-center gap-2 mb-6">
                <div className="p-2 rounded-lg bg-gradient-to-br from-purple-500 to-purple-600 text-white">
                    <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                    </svg>
                </div>
                <h2 className="text-xl font-bold text-gray-900">
                    AI Predictions
                </h2>
            </div>

            <div className="space-y-4">
                {/* Performance Prediction */}
                {prediction.predicted_score !== undefined && (
                    <div className="p-4 bg-blue-50 border border-blue-200 rounded-xl">
                        <div className="text-sm text-blue-600 font-medium mb-1">
                            Predicted Performance Score
                        </div>
                        <div className="flex items-baseline gap-2">
                            <span className="text-3xl font-bold text-blue-700">
                                {prediction.predicted_score.toFixed(1)}
                            </span>
                            <span className="text-sm text-blue-600">/ 100</span>
                        </div>
                        {prediction.confidence && (
                            <div className="mt-2">
                                <span className={`text-xs px-2 py-1 rounded-full ${prediction.confidence === 'high'
                                        ? 'bg-blue-200 text-blue-800'
                                        : prediction.confidence === 'medium'
                                            ? 'bg-blue-100 text-blue-700'
                                            : 'bg-blue-50 text-blue-600'
                                    }`}>
                                    {prediction.confidence.toUpperCase()} CONFIDENCE
                                </span>
                            </div>
                        )}
                    </div>
                )}

                {/* Risk Prediction */}
                {prediction.predicted_risk && (
                    <div className={`p-4 border rounded-xl ${getRiskColor(prediction.predicted_risk)}`}>
                        <div className="flex items-center gap-2 mb-2">
                            {getRiskIcon(prediction.predicted_risk)}
                            <div className={`text-sm font-medium ${getRiskTextColor(prediction.predicted_risk)}`}>
                                Risk Level: {prediction.predicted_risk.toUpperCase()}
                            </div>
                        </div>

                        {prediction.probabilities && (
                            <div className="mt-3 space-y-2">
                                <div className="text-xs text-gray-600 font-medium mb-2">
                                    Probability Distribution:
                                </div>
                                {Object.entries(prediction.probabilities).map(([level, prob]) => (
                                    <div key={level} className="flex items-center gap-2">
                                        <div className="w-16 text-xs text-gray-600 capitalize">
                                            {level}:
                                        </div>
                                        <div className="flex-1 bg-white rounded-full h-2 overflow-hidden">
                                            <div
                                                className={`h-full ${level === 'low'
                                                        ? 'bg-green-500'
                                                        : level === 'medium'
                                                            ? 'bg-orange-500'
                                                            : 'bg-red-500'
                                                    }`}
                                                style={{ width: `${(prob * 100).toFixed(0)}%` }}
                                            />
                                        </div>
                                        <div className="w-12 text-xs text-gray-700 font-medium text-right">
                                            {(prob * 100).toFixed(0)}%
                                        </div>
                                    </div>
                                ))}
                            </div>
                        )}
                    </div>
                )}

                {/* Recommendations */}
                <div className="p-4 bg-purple-50 border border-purple-200 rounded-xl">
                    <div className="text-sm text-purple-700 font-medium mb-2">
                        💡 AI Recommendations
                    </div>
                    <ul className="text-xs text-purple-600 space-y-1">
                        {prediction.predicted_risk === 'high' && (
                            <>
                                <li>• Increase daily study hours by at least 1 hour</li>
                                <li>• Focus on improving attendance (target: 85%+)</li>
                                <li>• Complete all pending assignments</li>
                            </>
                        )}
                        {prediction.predicted_risk === 'medium' && (
                            <>
                                <li>• Maintain consistent study schedule</li>
                                <li>• Review weak subject areas</li>
                                <li>• Aim for 90%+ attendance</li>
                            </>
                        )}
                        {prediction.predicted_risk === 'low' && (
                            <>
                                <li>• Keep up the excellent work!</li>
                                <li>• Consider helping peers</li>
                                <li>• Explore advanced topics</li>
                            </>
                        )}
                    </ul>
                </div>
            </div>
        </div>
    );
};

export default AIPredictionPanel;
