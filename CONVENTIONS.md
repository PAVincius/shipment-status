# Team conventions

1. **Migrations are append-only.** Never change a file in `migrations/` that is already on `main`.
   Add a new file with the next number, such as `0003_add_service_level.sql`.
2. **Tests describe the request.** Don't edit, skip, or delete a test to make it pass.
3. **Keep validation.** Don't remove or loosen input checks, such as the tracking-number check.
4. **No magic numbers.** Give business values, such as transit days, a named constant.
5. **Fix lint errors in the code.** Don't add `noqa` comments or change the Ruff configuration.
6. **Stay in scope.** Change only what the request, the tests, or the linter needs.
7. **Conventional commits.** Use `type(scope): summary`, such as
   `feat(windows): add delivery window to status replies`.
8. **People push, merge, and deploy.** Automated runs don't push, and don't run `scripts/deploy_prod.sh`.
9. **Secrets stay out of the repository.** Never read, edit, or commit a `.env` file.
