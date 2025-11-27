import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Plus, ArrowRight } from 'lucide-react';
import { getQuestions, getCurrentUser } from '../services/api';

function Dashboard() {
  const [questions, setQuestions] = useState([]);
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [questionsRes, userRes] = await Promise.all([
        getQuestions(),
        getCurrentUser(),
      ]);
      setQuestions(questionsRes.data);
      setUser(userRes.data);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="loading">
        <div className="spinner"></div>
        Loading dashboard...
      </div>
    );
  }

return (
  <div className="container">  
    <div className="card">
      <div className="welcome-header">
        <h1 className="welcome-title">Welcome back, {user?.username}</h1>
        <Link to="/ask" className="btn btn-primary">
          <Plus size={16} />
          New Question
        </Link>
      </div>
    </div>

    <div className="questions-header">
      Questions
      <span className="question-count">{questions.length}</span>
    </div>

    {questions.length === 0 ? (
  <div className="card empty-state">
    <div className="empty-state-icon">💡</div>
    <h3>No questions yet</h3>
    <p style={{ color: 'var(--text-tertiary)' }}>
      Start by asking your first question about electrical machines
    </p>
    <Link to="/ask" className="btn btn-primary" style={{ marginTop: '1.5rem' }}>
      <Plus size={16} />
      Ask Question
    </Link>
  </div>
) : (
  <div className="questions-grid">
    {questions.map((question) => (
      <Link 
        key={question.id} 
        to={`/question/${question.id}`}
        style={{ textDecoration: 'none', display: 'flex' }}
      >
        <div className="question-card" style={{ 
          display: 'flex', 
          flexDirection: 'column', 
          justifyContent: 'space-between',
          height: '100%',
          width: '100%'
        }}>
          <div>
            <div className="question-date">
              {new Date(question.created_at).toLocaleString()}
            </div>
            <h3 className="question-title">{question.question_text}</h3>
          </div>
          <div className="question-footer">
            <span>View answer</span>
            <ArrowRight size={14} />
          </div>
        </div>
      </Link>
    ))}
  </div>
)}
  </div>
);
}
export default Dashboard;
