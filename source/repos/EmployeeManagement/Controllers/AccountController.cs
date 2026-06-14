using EmployeeManagement.Models;
using Microsoft.AspNetCore.Mvc;

namespace EmployeeManagement.Controllers
{
    public class AccountController : Controller
    {
        private readonly EmployeeContext _context;

        public AccountController(EmployeeContext context)
        {
            _context = context;
            // receives database connection
        }

        // GET - show login page
        public IActionResult Login()
        {
            return View();
        }

        // POST - validate login
        [HttpPost]
        public IActionResult Login(string username, string password)
        {
            // check if user exists in database with matching username and password
            var user = _context.Users
                .FirstOrDefault(u => u.Username == username && u.PasswordHash == password);

            if (user != null)
            {
                // store username in session
                HttpContext.Session.SetString("Username", user.Username);
                return RedirectToAction("Index", "Employee");
                // redirect to employee list on successful login
            }

            ViewBag.Error = "Invalid username or password";
            return View();
            // show error if login fails
        }

        // logout - clear session
        public IActionResult Logout()
        {
            HttpContext.Session.Clear();
            return RedirectToAction("Login");
        }
    }
}