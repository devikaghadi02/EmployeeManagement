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

        //SELECT
        public IActionResult Index()
        {
                var employees = _context.EmployeeMaster.ToList();
                return View(employees);
        }

        //INSERT 
        public IActionResult Create()
        {
                return View();
        }

        [HttpPost]
        public IActionResult Create(Employee employee)
        {
                employee.CreatedDate = DateTime.Now;
                employee.IsActive = true;
                _context.EmployeeMaster.Add(employee);
                _context.SaveChanges();
                return RedirectToAction("Index");
;       }

        //UPDATE
        public IActionResult Edit(int id)
        {
                var employee = _context.EmployeeMaster.Find(id);
                return View (employee);
        }

        //UPDATE - updated data saved
        [HttpPost]
        public IActionResult Edit(Employee  employee)
        {
                employee.UpdatedDate    = DateTime.Now;
                _context.EmployeeMaster.Update(employee);
                _context.SaveChanges();
                return RedirectToAction("Index");
        }

        //DELETE
        public IActionResult Delete(int id)
        {
            var employee = _context.EmployeeMaster.Find(id);
            return View(employee);
            // finds employee by id and sends to delete view to show details
        }

        // DELETE - actually delete after confirmation
        [HttpPost]
        public IActionResult Delete(int id, Employee employee)
        {
            var emp = _context.EmployeeMaster.Find(id);
            _context.EmployeeMaster.Remove(emp);
            _context.SaveChanges();
            // removes the employee from database and saves
            return RedirectToAction("Index");
            // redirects back to the list
        }

    }
}
