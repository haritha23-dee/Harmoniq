import { Navigate } from "react-router-dom";

// Simple guard: checks if a user object was saved to localStorage after sign-in.
function ProtectedRoute({ children }) {
  const savedUser = localStorage.getItem("harmoniq_user");

  if (!savedUser) {
    return <Navigate to="/signin" replace />;
  }

  return children;
}

export default ProtectedRoute;
