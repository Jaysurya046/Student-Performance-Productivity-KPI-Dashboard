import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

export interface KPIData {
    attendance_percentage: number;
    avg_study_hours: number;
    performance_index: number;
    avg_risk_score: number;
    completion_rate: number;
    engagement_score: number;
    total_students: number;
    total_records: number;
    risk_distribution: {
        low?: number;
        medium?: number;
        high?: number;
    };
}

export interface TrendData {
    week: number;
    avg_performance_score: number;
    daily_study_hours: number;
    attendance_percentage: number;
    engagement_score: number;
    quiz_score: number;
    exam_score: number;
}

export interface SubjectData {
    subject: string;
    avg_score: number;
    avg_study_hours: number;
    avg_attendance: number;
    student_count: number;
}

export interface FeatureImportance {
    feature: string;
    importance: number;
}

export interface FeatureImportanceData {
    performance_prediction: FeatureImportance[];
    risk_classification: FeatureImportance[];
}

export interface PredictionRequest {
    attendance_percentage: number;
    daily_study_hours: number;
    assignment_completion_rate: number;
    quiz_score: number;
    exam_score?: number;
    goals_achieved: number;
    days_active: number;
    study_consistency: number;
    performance_trend_slope?: number;
    engagement_score: number;
    study_efficiency: number;
    week: number;
}

export interface PerformancePrediction {
    predicted_score: number;
    confidence: string;
}

export interface RiskPrediction {
    predicted_risk: string;
    probabilities: {
        low: number;
        medium: number;
        high: number;
    };
}

class APIService {
    private baseURL: string;

    constructor() {
        this.baseURL = API_BASE_URL;
    }

    async getKPIs(): Promise<KPIData> {
        const response = await axios.get(`${this.baseURL}/kpis`);
        return response.data;
    }

    async getTrends(subject?: string): Promise<TrendData[]> {
        const params = subject ? { subject } : {};
        const response = await axios.get(`${this.baseURL}/trends`, { params });
        return response.data;
    }

    async getSubjects(): Promise<SubjectData[]> {
        const response = await axios.get(`${this.baseURL}/subjects`);
        return response.data;
    }

    async getFeatureImportance(): Promise<FeatureImportanceData> {
        const response = await axios.get(`${this.baseURL}/feature-importance`);
        return response.data;
    }

    async predictPerformance(data: PredictionRequest): Promise<PerformancePrediction> {
        const response = await axios.post(`${this.baseURL}/predict/performance`, data);
        return response.data;
    }

    async predictRisk(data: PredictionRequest): Promise<RiskPrediction> {
        const response = await axios.post(`${this.baseURL}/predict/risk`, data);
        return response.data;
    }

    async getRiskDistribution() {
        const response = await axios.get(`${this.baseURL}/analytics/risk-distribution`);
        return response.data;
    }

    async getCorrelations() {
        const response = await axios.get(`${this.baseURL}/analytics/correlations`);
        return response.data;
    }
}

export const apiService = new APIService();
