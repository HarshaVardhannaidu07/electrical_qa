import { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeft } from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { getQuestion } from '../services/api';

function ViewQuestion() {
  const { id } = useParams();
  const [question, setQuestion] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchQuestion();
  }, [id]);

  const fetchQuestion = async () => {
    try {
      const response = await getQuestion(id);
      setQuestion(response.data);
    } catch (error) {
      console.error('Error fetching question:', error);
      setError('Failed to load question');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="loading">
        <div className="spinner"></div>
        Loading question...
      </div>
    );
  }

  if (error || !question) {
    return (
      <div className="container">
        <div className="card">
          <h3>{error || 'Question not found'}</h3>
          <Link to="/dashboard" className="btn btn-primary">
            Back to Dashboard
          </Link>
        </div>
      </div>
    );
  }

  const answer = question.answer;

  return (
    <div className="container">
      <Link to="/dashboard" className="btn btn-secondary" style={{ marginBottom: '1.5rem' }}>
        <ArrowLeft size={16} />
        Back to Dashboard
      </Link>

      {/* Question Card */}
      <div className="card">
        <div className="question-meta">
          <span>Asked by {question.user?.username || 'Unknown'}</span>
          <span>{new Date(question.created_at).toLocaleString()}</span>
        </div>
        <h2 className="question-title" style={{ fontSize: '1.5rem', marginBottom: 0 }}>
          {question.question_text}
        </h2>
      </div>

      {/* Answer Card */}
      {answer ? (
        <div className="card answer-card">
          <div className="answer-header">
            <h4>AI Generated Answer</h4>
            <small>{answer.source}</small>
          </div>

          <div className="answer-text">
            <ReactMarkdown remarkPlugins={[remarkGfm]}>
              {answer.answer_text}
            </ReactMarkdown>
          </div>

          <div className="answer-footer">
            <p className="question-meta" style={{ margin: 0 }}>
              Generated: {new Date(answer.created_at).toLocaleString()}
            </p>
            <Link to="/ask" className="btn btn-primary">
              Ask Another Question
            </Link>
          </div>
        </div>
      ) : (
        <div className="card empty-state">
          <div className="empty-state-icon">⏳</div>
          <h3>Generating Answer...</h3>
          <p>Please wait while AI processes your question.</p>
          <button 
            onClick={fetchQuestion} 
            className="btn btn-primary"
            style={{ marginTop: '1rem' }}
          >
            Refresh
          </button>
        </div>
      )}
    </div>
  );
}

export default ViewQuestion;
