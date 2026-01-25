# Code Review Checklist

This checklist provides a systematic approach to conducting thorough code reviews.

## 1. Code Quality & Readability

### Naming Conventions
- [ ] Variables use clear, descriptive names (avoid single letters except loop counters)
- [ ] Functions/methods named with verbs describing their action
- [ ] Classes named with nouns representing entities
- [ ] Constants in UPPER_CASE (language-specific)
- [ ] Boolean variables prefixed appropriately (is_, has_, should_, etc.)

### Code Organization
- [ ] Functions are small and focused (single responsibility)
- [ ] Files organized logically by feature/domain
- [ ] Related code grouped together
- [ ] Clear separation between business logic and infrastructure
- [ ] Appropriate abstraction levels

### Documentation
- [ ] Complex logic has explanatory comments
- [ ] Public APIs have docstrings/JSDoc
- [ ] README explains project setup and usage
- [ ] Architecture decisions documented
- [ ] TODO/FIXME comments tracked

### Readability
- [ ] Code follows consistent style guide
- [ ] Indentation and formatting consistent
- [ ] No dead/commented-out code
- [ ] Magic numbers replaced with named constants
- [ ] Minimal nesting depth (< 4 levels)

## 2. Architecture & Design

### Structure
- [ ] Clear separation of concerns (MVC, layered architecture, etc.)
- [ ] Modules/packages properly bounded
- [ ] Dependencies point in correct direction (no circular deps)
- [ ] Domain logic independent of frameworks
- [ ] Infrastructure abstracted from business logic

### Design Patterns
- [ ] Appropriate patterns used (not over-engineered)
- [ ] No obvious anti-patterns (god objects, spaghetti code)
- [ ] Dependency injection where appropriate
- [ ] Strategy/factory patterns for polymorphism
- [ ] Observer pattern for event-driven code

### Interfaces & Contracts
- [ ] Interfaces clearly defined
- [ ] Public APIs stable and well-designed
- [ ] Internal vs external boundaries clear
- [ ] Type contracts enforced
- [ ] API versioning strategy in place

### Scalability
- [ ] No obvious bottlenecks
- [ ] Stateless design where possible
- [ ] Async operations for I/O-bound tasks
- [ ] Connection pooling for databases
- [ ] Horizontal scaling considerations

## 3. Performance

### Algorithms & Data Structures
- [ ] Appropriate algorithmic complexity (avoid O(n²) where O(n log n) possible)
- [ ] Correct data structure choice (HashMap vs List, etc.)
- [ ] No unnecessary iterations
- [ ] Early returns to avoid unnecessary processing
- [ ] Lazy loading where appropriate

### Database
- [ ] Queries optimized (proper indexing)
- [ ] No N+1 query problems
- [ ] Batch operations used where possible
- [ ] Appropriate use of transactions
- [ ] Database connection pooling

### Caching
- [ ] Cache strategy defined
- [ ] Cache invalidation handled correctly
- [ ] Appropriate cache levels (memory, distributed, CDN)
- [ ] Memoization for expensive computations
- [ ] Cache hit/miss monitoring

### Resource Management
- [ ] File handles closed properly
- [ ] Database connections released
- [ ] Memory leaks prevented
- [ ] Large objects disposed when done
- [ ] Streaming for large data sets

## 4. Security

### Input Validation
- [ ] All user input validated
- [ ] SQL injection prevented (parameterized queries)
- [ ] XSS vulnerabilities addressed
- [ ] CSRF protection in place
- [ ] Path traversal attacks prevented

### Authentication & Authorization
- [ ] Strong authentication mechanism
- [ ] Passwords hashed with salt (bcrypt, Argon2)
- [ ] JWT/session tokens secured
- [ ] Role-based access control implemented
- [ ] Least privilege principle followed

### Data Protection
- [ ] Sensitive data encrypted at rest
- [ ] TLS/HTTPS for data in transit
- [ ] No secrets in code/version control
- [ ] PII handling complies with regulations
- [ ] Secure logging (no sensitive data in logs)

### Dependencies
- [ ] Third-party packages audited for vulnerabilities
- [ ] Dependency versions pinned
- [ ] Regular security updates
- [ ] Minimal dependency footprint
- [ ] License compliance

## 5. Error Handling & Logging

### Error Handling
- [ ] Exceptions caught at appropriate levels
- [ ] Specific exceptions caught (not generic catch-all)
- [ ] Resources cleaned up in finally blocks
- [ ] Meaningful error messages
- [ ] Graceful degradation on errors

### Logging
- [ ] Appropriate log levels (DEBUG, INFO, WARN, ERROR)
- [ ] Contextual information in logs
- [ ] No sensitive data logged
- [ ] Structured logging for easier parsing
- [ ] Log rotation configured

### Monitoring
- [ ] Key metrics tracked
- [ ] Performance monitoring in place
- [ ] Error tracking configured
- [ ] Alerting for critical issues
- [ ] Health check endpoints

## 6. Testing

### Test Coverage
- [ ] Unit tests for business logic
- [ ] Integration tests for API endpoints
- [ ] E2E tests for critical user flows
- [ ] Edge cases covered
- [ ] Negative test cases included

### Test Quality
- [ ] Tests are readable and maintainable
- [ ] Tests are independent (no interdependencies)
- [ ] Appropriate use of mocks/stubs
- [ ] Test data clearly defined
- [ ] Fast test execution

### Testing Strategy
- [ ] Test pyramid followed (more unit, fewer E2E)
- [ ] CI runs tests automatically
- [ ] Test failures break the build
- [ ] Code coverage tracked
- [ ] Performance tests for critical paths

## 7. Version Control & DevOps

### Git Practices
- [ ] Meaningful commit messages
- [ ] Atomic commits (one logical change per commit)
- [ ] Feature branches used
- [ ] No large binary files in Git
- [ ] .gitignore properly configured

### CI/CD
- [ ] Automated builds configured
- [ ] Tests run on every commit
- [ ] Linting/static analysis in pipeline
- [ ] Deployment automation
- [ ] Rollback strategy defined

### Documentation
- [ ] CONTRIBUTING.md for contributors
- [ ] CHANGELOG maintained
- [ ] API documentation generated
- [ ] Deployment instructions clear
- [ ] Environment setup documented

## 8. Language-Specific Checks

### Python
- [ ] Type hints used (PEP 484)
- [ ] PEP 8 style guide followed
- [ ] Virtual environment used
- [ ] requirements.txt/Pipfile maintained
- [ ] No mutable default arguments

### JavaScript/TypeScript
- [ ] ESLint configured
- [ ] TypeScript strict mode enabled
- [ ] Async/await used over callbacks
- [ ] No var (use const/let)
- [ ] Package.json scripts defined

### Java
- [ ] Proper exception hierarchy
- [ ] Interfaces over abstract classes
- [ ] Immutability preferred
- [ ] Streams API for collections
- [ ] Maven/Gradle properly configured

### Go
- [ ] Error handling explicit
- [ ] Goroutine leaks prevented
- [ ] Context used for cancellation
- [ ] go fmt applied
- [ ] go vet passes

## 9. Code Smells to Watch For

- [ ] **Long methods** (> 50 lines)
- [ ] **Large classes** (> 500 lines)
- [ ] **Long parameter lists** (> 4 parameters)
- [ ] **Duplicated code** (DRY principle violation)
- [ ] **Dead code** (unused variables, functions)
- [ ] **God objects** (classes doing too much)
- [ ] **Feature envy** (method using another class's data more than its own)
- [ ] **Primitive obsession** (using primitives instead of objects)
- [ ] **Switch statements** (consider polymorphism)
- [ ] **Temporary fields** (fields only used sometimes)

## 10. Project-Specific Considerations

- [ ] Follows team coding standards
- [ ] Consistent with existing codebase patterns
- [ ] Meets performance requirements
- [ ] Complies with regulatory requirements
- [ ] Satisfies acceptance criteria
- [ ] No breaking changes without versioning
- [ ] Migration path for breaking changes
- [ ] Backward compatibility maintained

---

## Review Completion

After completing the review:

1. ✅ Categorize findings by severity
2. ✅ Prioritize top 5-10 issues
3. ✅ Provide specific code examples
4. ✅ Suggest actionable solutions
5. ✅ Highlight positive aspects
6. ✅ Create markdown report
