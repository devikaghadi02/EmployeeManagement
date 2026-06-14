using EmployeeManagement.Models;
using Microsoft.AspNetCore.Mvc;

namespace EmployeeManagement.Controllers
{
    public class EmployeeController : Controller
    {
        private readonly EmployeeContext _context;

        public EmployeeController(EmployeeContext context)
        {
            _context = context;
        }

        // checks if user is logged in
        private bool IsLoggedIn()
        {
            return HttpContext.Session.GetString("Username") != null;
        }

        // SELECT
        public IActionResult Index()
        {
            if (!IsLoggedIn()) return RedirectToAction("Login", "Account");
            var employees = _context.EmployeeMaster.ToList();
            return View(employees);
        }

        // INSERT - show empty form
        public IActionResult Create()
        {
            if (!IsLoggedIn()) return RedirectToAction("Login", "Account");
            return View();
        }

        // INSERT - save form data
        [HttpPost]
        public IActionResult Create(Employee employee)
        {
            if (!IsLoggedIn()) return RedirectToAction("Login", "Account");
            employee.CreatedDate = DateTime.Now;
            employee.IsActive = true;
            _context.EmployeeMaster.Add(employee);
            _context.SaveChanges();
            return RedirectToAction("Index");
        }

        // UPDATE - show form with existing data
        public IActionResult Edit(int id)
        {
            if (!IsLoggedIn()) return RedirectToAction("Login", "Account");
            var employee = _context.EmployeeMaster.Find(id);
            return View(employee);
        }

        // UPDATE - save updated data
        [HttpPost]
        public IActionResult Edit(Employee employee)
        {
            if (!IsLoggedIn()) return RedirectToAction("Login", "Account");
            employee.UpdatedDate = DateTime.Now;
            _context.EmployeeMaster.Update(employee);
            _context.SaveChanges();
            return RedirectToAction("Index");
        }

        // DELETE - show confirmation page
        public IActionResult Delete(int id)
        {
            if (!IsLoggedIn()) return RedirectToAction("Login", "Account");
            var employee = _context.EmployeeMaster.Find(id);
            return View(employee);
        }

        // DELETE - actually delete after confirmation
        [HttpPost]
        public IActionResult Delete(int id, Employee employee)
        {
            if (!IsLoggedIn()) return RedirectToAction("Login", "Account");
            var emp = _context.EmployeeMaster.Find(id);
            _context.EmployeeMaster.Remove(emp);
            _context.SaveChanges();
            return RedirectToAction("Index");
        }
    }
}