import { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { ArrowLeft, Send } from 'lucide-react';
import { createQuestion } from '../services/api';

function AskQuestion() {
  const [questionText, setQuestionText] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!questionText.trim()) return;

    setError('');
    setLoading(true);

    try {
      const response = await createQuestion({
        question_text: questionText,
        category: 'General'
      });
      navigate(`/question/${response.data.id}`);
    } catch (err) { //eslint-disable-line no-unused-vars
      setError('Failed to create question. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <Link to="/dashboard" className="btn btn-secondary" style={{ marginBottom: '1.5rem' }}>
        <ArrowLeft size={16} />
        Back
      </Link>

      <div className="card">
        <h1 className="card-header">Ask a Question</h1>

        {error && (
          <div className="alert alert-error">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label className="form-label">Your Question</label>
            <textarea
              className="form-control"
              placeholder="What is the working principle of a DC motor?"
              value={questionText}
              onChange={(e) => setQuestionText(e.target.value)}
              required
              rows="8"
            />
            <p style={{ color: 'var(--text-tertiary)', fontSize: '0.85rem', marginTop: '0.5rem' }}>
              Be specific for better AI responses. Include technical details if needed.
            </p>
          </div>

          <button 
            type="submit" 
            className="btn btn-primary btn-block"
            disabled={loading || !questionText.trim()}
          >
            {loading ? (
              <>
                <div className="spinner" style={{ width: '16px', height: '16px', margin: 0 }}></div>
                Generating Answer...
              </>
            ) : (
              <>
                <Send size={16} />
                Get Answer
              </>
            )}
          </button>
        </form>
      </div>
    </div>
  );
}

export default AskQuestion;
